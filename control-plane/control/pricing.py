"""Plans, add-ons, credit packs and GST, in paise (1 rupee = 100 paise). Source: production plan §3c and §7 and
docs/research/costing/oracle_per_install.py (6 Dec 2026). Prices are ex-GST; GST (18%) is added on every order.

Credits: 1 credit = Rs 1, stored in paise like money, so 0.5 credits a minute is 50 units.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import ceil

GST_RATE_BP = 1800  # 18.00% in basis points
MONTHS = {"monthly": 1, "yearly": 12}


@dataclass(frozen=True)
class Plan:
    key: str
    name: str
    per_emp_monthly: int      # paise per employee per month, billed monthly
    per_emp_yearly: int       # paise per employee per month, billed yearly
    server_fee: int           # paise per month (0 = included)
    min_seats: int
    max_seats: int
    ocpus: int
    memory_gb: int
    disk_gb: int
    sleeps: bool              # scale-to-zero with office hours (Starter, Basic, Business)
    always_on_price: int      # paise per month for the Always-on add-on (0 = included / not offered)
    credit_rate: int          # after-hours credit units (paise) per started minute
    rank: int                 # for upgrade/downgrade


# Keys are stored on subscriptions, so they never change: "starter" is the 50-200 plan, shown as Basic since the owner
# added the under-50 Starter ("small") on 6 Dec. Starter has the highest per-employee price so that a 10-person
# company earns the same worst-case profit percentage as Basic at 50 (costing/oracle_per_install.py).
PLANS: dict[str, Plan] = {
    "small": Plan("small", "Starter", 15900, 14900, 219900, 10, 49, 1, 4, 50, True, 179900, 50, 0),
    "starter": Plan("starter", "Basic", 4900, 4400, 199900, 50, 200, 1, 4, 50, True, 179900, 50, 1),
    "business": Plan("business", "Business", 7900, 6900, 249900, 75, 1000, 2, 8, 100, True, 349900, 100, 2),
    "enterprise": Plan("enterprise", "Enterprise", 12300, 10500, 0, 300, 3000, 4, 16, 200, False, 0, 0, 3),
    "enterprise_plus": Plan("enterprise_plus", "Enterprise Plus", 11200, 9500, 0, 1500, 10000, 8, 32, 500, False, 0, 0, 4),
}


@dataclass(frozen=True)
class CreditPack:
    key: str
    price: int    # paise, ex-GST
    credits: int  # credit units (paise)


CREDIT_PACKS: dict[str, CreditPack] = {
    "small": CreditPack("small", 50000, 50000),
    "medium": CreditPack("medium", 200000, 220000),   # +10%
    "large": CreditPack("large", 500000, 575000),     # +15%
}
CREDIT_VALID_DAYS = 365


def rupees(paise: int) -> str:
    """Indian grouping: 142500000 -> 'Rs 14,25,000' style digits (without the symbol)."""
    neg, paise = paise < 0, abs(paise)
    r, p = divmod(paise, 100)
    s = str(r)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    out = s if p == 0 else f"{s}.{p:02d}"
    return ("-" if neg else "") + out


def billable_seats(plan: Plan, employees: int) -> int:
    """Seats billed: the company's employees, but never fewer than the plan minimum (10 employees on Basic pay for 50)."""
    return max(employees, plan.min_seats)


def check_seats(plan: Plan, seats: int) -> None:
    if seats < 1:
        raise ValueError("Number of employees must be at least 1")
    if seats > plan.max_seats:
        raise ValueError(f"{plan.name} is for up to {plan.max_seats} employees: choose a bigger plan")


def monthly_subtotal(plan: Plan, seats: int, cycle: str, always_on: bool) -> int:
    """Ex-GST paise per month for the plan as configured (yearly uses the yearly per-employee rate)."""
    per = plan.per_emp_yearly if cycle == "yearly" else plan.per_emp_monthly
    return per * seats + plan.server_fee + (plan.always_on_price if always_on and plan.sleeps else 0)


def period_subtotal(plan: Plan, seats: int, cycle: str, always_on: bool) -> int:
    return monthly_subtotal(plan, seats, cycle, always_on) * MONTHS[cycle]


def starter_vs_basic(cycle: str = "yearly") -> int:
    """Employees from which Basic, billed for its 50-seat minimum, costs less than Starter (14 at today's prices)."""
    small, basic = PLANS["small"], PLANS["starter"]
    floor = monthly_subtotal(basic, basic.min_seats, cycle, False)
    return next(n for n in range(small.min_seats, small.max_seats + 2)
                if monthly_subtotal(small, billable_seats(small, n), cycle, False) > floor)


def cheaper_plan(plan: Plan, employees: int, cycle: str, always_on: bool) -> Plan | None:
    """A plan that costs less for this many employees (e.g. 14+ on Starter: Basic billed for 50), else None."""
    mine = monthly_subtotal(plan, billable_seats(plan, employees), cycle, always_on)
    best = min((p for p in PLANS.values() if employees <= p.max_seats and p.sleeps == plan.sleeps),
               key=lambda p: monthly_subtotal(p, billable_seats(p, employees), cycle, always_on))
    return best if monthly_subtotal(best, billable_seats(best, employees), cycle, always_on) < mine else None


@dataclass(frozen=True)
class Tax:
    subtotal: int
    cgst: int
    sgst: int
    igst: int

    @property
    def gst(self) -> int:
        return self.cgst + self.sgst + self.igst

    @property
    def total(self) -> int:
        return self.subtotal + self.gst


def tax(subtotal: int, seller_state: str, buyer_state: str) -> Tax:
    """Intra-state supply: CGST 9% + SGST 9%; otherwise IGST 18%. Rounded to the paisa."""
    gst = (subtotal * GST_RATE_BP + 5000) // 10000
    if seller_state and buyer_state == seller_state:
        half = gst // 2
        return Tax(subtotal, half, gst - half, 0)
    return Tax(subtotal, 0, 0, gst)


def prorate(amount_per_period: int, remaining_seconds: float, period_seconds: float) -> int:
    if period_seconds <= 0 or remaining_seconds <= 0:
        return 0
    return ceil(amount_per_period * min(1.0, remaining_seconds / period_seconds))


def after_hours_units(seconds: float, plan: Plan) -> int:
    """Per started minute, 1-minute minimum (matches Oracle's per-second billing with a 1-minute minimum)."""
    if seconds <= 0 or plan.credit_rate == 0:
        return 0
    return max(1, ceil(seconds / 60)) * plan.credit_rate


# GST state codes (place of supply). Kept short: code -> name.
OUTSIDE_INDIA = "96"
STATES = {
    "01": "Jammu and Kashmir", "02": "Himachal Pradesh", "03": "Punjab", "04": "Chandigarh", "05": "Uttarakhand",
    "06": "Haryana", "07": "Delhi", "08": "Rajasthan", "09": "Uttar Pradesh", "10": "Bihar", "11": "Sikkim",
    "12": "Arunachal Pradesh", "13": "Nagaland", "14": "Manipur", "15": "Mizoram", "16": "Tripura", "17": "Meghalaya",
    "18": "Assam", "19": "West Bengal", "20": "Jharkhand", "21": "Odisha", "22": "Chhattisgarh", "23": "Madhya Pradesh",
    "24": "Gujarat", "26": "Dadra and Nagar Haveli and Daman and Diu", "27": "Maharashtra", "29": "Karnataka",
    "30": "Goa", "31": "Lakshadweep", "32": "Kerala", "33": "Tamil Nadu", "34": "Puducherry",
    "35": "Andaman and Nicobar Islands", "36": "Telangana", "37": "Andhra Pradesh", "38": "Ladakh",
    # GST portal code for a buyer outside India (export of services). IGST 18% is charged, like any inter-state
    # sale, until Harkeswanen files a Letter of Undertaking and the CA confirms zero-rating (RAZORPAY_SETUP.md).
    OUTSIDE_INDIA: "Outside India (export)",
}
