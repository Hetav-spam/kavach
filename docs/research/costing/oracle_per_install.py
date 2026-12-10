"""Kavach costing on Oracle Cloud, one paid Arm server per company with scale-to-zero (re-reviewed 6 Dec 2026).

Owner rule: at least 50-60% profit after every cost, AI included. Two numbers are reported:
  1. Per-customer margin: the customer's bill against everything that customer costs us (server, disk, backups, AI,
     email, support, payment fees, bad debt, refunds, churn wind-down), plus 10% contingency.
  2. Business margin by scale: all customers together against the per-customer costs AND Harkeswanen's fixed costs
     (control plane, staging, CI, app stores, signing, CA, VAPT, legal, insurance, ISO), using a plan mix.
Founder salaries are not a cost here (they come out of profit); paid support staff are, inside "support".

Worst case everywhere unless a line says "typical": Oracle list prices, annual (discounted) price, minimum billable
seats, Starter/Basic/Business awake 45% of the month, Enterprise always on, full storage and AI quotas, every AI call at
Gemini 3.5 Flash-Lite ($0.30/$2.50 per 1M tokens) with a 50% retry buffer, Razorpay worst card mix.
Sources and reasoning: production plan doc, sections 6, 6b and 7. Run: python3 oracle_per_install.py
"""
FX = 88          # Rs per USD
HOURS = 730
OCPU_H, GB_H = 0.01, 0.0015          # Ampere A1, USD per hour; Oracle bills per second, 1-minute minimum, not while stopped
DISK_GB_M = 0.0255 + 0.017           # block volume + balanced performance, USD per GB-month (billed while stopped)

# Razorpay standard (India): 2% domestic, 3% Amex/corporate/Diners, +0.99% on subscriptions, 18% GST on the fee
PAY_WORST = (0.03 + 0.0099) * 1.18   # 4.71%
PAY_TYPICAL = (0.02 + 0.0099) * 1.18  # 3.53%
BAD, CONT = 0.02, 0.10               # bad debt, contingency on all costs
EXTRA = 300                          # per install per month: Hyderabad backups' transfer, monitoring, wake gate, updates
CHURN = 0.02                         # customers leaving per month (wind-down cost below)
REFUND_RATE, LIFE_MONTHS = 0.05, 24  # 5% of new customers take the 14-day refund; average customer life
TARGET = 0.55

AI_IN, AI_OUT = 0.30e-6, 2.50e-6     # gemini-3.5-flash-lite (no shutdown date announced as of 6 Dec 2026)
CLASSIFY = (900 * AI_IN + 100 * AI_OUT) * 1.5 * FX
ANSWER = (8000 * AI_IN + 600 * AI_OUT) * 1.5 * FX
EMAIL = 6 * 0.90 / 1000 * FX         # 6 emails per employee per month (OTP, alerts) at Resend overage price


def server(ocpu, ram, disk, awake=0.45):
    return (HOURS * awake * (ocpu * OCPU_H + ram * GB_H) + disk * DISK_GB_M) * FX


def disk(gb):
    return gb * DISK_GB_M * FX


# name: monthly, annual, server fee, min seats, typical, max, (ocpu, ram, disk GB, awake), per-employee cost
# per-employee cost: backup storage + classifications + written answers + email + support/onboarding
PLANS = {
    # One rule (owner, 10 Dec): base price for the first `lo` employees + a price per extra employee. Expressed here as
    # fee = yearly base - lo x yearly extra, so revenue = a x seats + fee. Monthly bills use the monthly base (docs/PRICING.md).
    "Starter":         dict(m=59, a=53, fee=4319 - 530, mfee=4799 - 590, lo=10, typ=25, hi=49, spec=[(1, 4, 50, 0.45)],
                            emp=0.77 + 10 * CLASSIFY + 0 * ANSWER + EMAIL + 1.88),
    "Basic":           dict(m=49, a=43, fee=6335 - 2150, mfee=7199 - 2450, lo=50, typ=80, hi=149, spec=[(1, 4, 50, 0.45)],
                            emp=0.77 + 10 * CLASSIFY + 0 * ANSWER + EMAIL + 1.88),
    "Business":        dict(m=39, a=33, fee=10405 - 4950, mfee=12099 - 5850, lo=150, typ=250, hi=499, spec=[(2, 8, 100, 0.45)],
                            emp=1.54 + 20 * CLASSIFY + 5 * ANSWER + EMAIL + 2.25),
    "Enterprise":      dict(m=69, a=57, fee=50399 - 28500, mfee=59999 - 34500, lo=500, typ=700, hi=1499, spec=[(4, 16, 200, 1.0)],
                            emp=3.08 + 40 * CLASSIFY + 10 * ANSWER + EMAIL + 2.46),
    "Enterprise Plus": dict(m=79, a=64, fee=176299 - 96000, mfee=214999 - 118500, lo=1500, typ=3000, hi=10000, spec=[(8, 32, 500, 1.0), (4, 16, 500, 1.0)],
                            emp=6.16 + 40 * CLASSIFY + 10 * ANSWER + EMAIL + 2.46),
}
for p in PLANS.values():
    p["srv"] = sum(server(*s) for s in p["spec"])
    p["disk"] = sum(disk(s[2]) for s in p["spec"])


def customer(plan, employees, annual=True, pay=PAY_WORST, srv=None):
    """Monthly revenue and cost of one customer. Seats billed = max(employees, plan minimum)."""
    p = PLANS[plan]
    seats = max(employees, p["lo"])
    revenue = (p["a"] * seats + p["fee"]) if annual else (p["m"] * seats + p["mfee"])
    srv = p["srv"] if srv is None else srv
    # Leaving customers: read-only server to day 30 unpaid, then disk only to day 90 (deletion).
    wind_down = CHURN * (srv + 2 * p["disk"])
    # Refunds: we lose ~14 days of server and the Razorpay fee (not returned on refunds), spread over a customer life.
    refund = REFUND_RATE * (srv * 14 / 30 + pay * revenue * (12 if annual else 1)) / LIFE_MONTHS
    cost = (srv + EXTRA + p["emp"] * employees + wind_down + refund) * (1 + CONT) + revenue * (pay + BAD)
    return revenue, cost


def margin(plan, employees, **kw):
    r, c = customer(plan, employees, **kw)
    return (r - c) / r


# Harkeswanen fixed costs, Rs per month, by number of customers. CI assumes the repo is private with the
# mitigations in section 6b (self-hosted Linux runner, native builds on release tags only); public costs Rs 0.
def fixed(n, ci="private_mitigated"):
    lines = {
        "Control plane + records DB + GlitchTip": 2441 if n <= 100 else 4859 * 2,   # 2 OCPU/12 GB; HA pair at scale
        "Staging + demo server": 1865,
        "GitHub Actions": {"public": 0, "private_mitigated": 1200, "private_as_today": 23800}[ci],
        "Resend (email base plan)": 1760 if n <= 100 else 7920,
        "UptimeRobot (watches control plane, gate, site)": 1000,
        "Domains + business email": 400,
        "Apple developer ($99/yr)": 726,
        "Google Play ($25 once, over 1 yr)": 183,
        "Windows code signing": 2200,
        "CA + GST filing": 3000 if n <= 100 else 10000,
        "VAPT (Rs 1 lakh/yr; 2/yr at scale)": 8333 if n <= 100 else 16667,
        "Legal (terms, DPA, notices)": 4167,
        "Cyber + professional insurance": 4167 if n <= 100 else 12500,
        "ISO 27001 (from 100 customers)": 0 if n < 100 else 25000,
    }
    return lines


MIX = {"Starter": 0.10, "Basic": 0.40, "Business": 0.35, "Enterprise": 0.12, "Enterprise Plus": 0.03}


def business(n, worst=True, ci="private_mitigated"):
    rev = cost = 0.0
    for plan, share in MIX.items():
        p = PLANS[plan]
        emp = p["lo"] if worst else p["typ"]
        r, c = customer(plan, emp, annual=worst, pay=PAY_WORST if worst else PAY_TYPICAL)
        rev += r * share * n
        cost += c * share * n
    cost += sum(fixed(n, ci).values()) * (1 + CONT)
    return rev, cost, (rev - cost) / rev


if __name__ == "__main__":
    print(f"AI per call: classify Rs {CLASSIFY:.3f}, answer Rs {ANSWER:.3f}; email Rs {EMAIL:.2f}/employee; "
          f"Razorpay worst {PAY_WORST:.2%}, typical {PAY_TYPICAL:.2%}\n")
    print("1. Per-customer margin (worst = minimum seats, annual price, worst card mix)")
    for name, p in PLANS.items():
        worst = margin(name, p["lo"])
        print(f"  {name:16} server Rs {p['srv']:7,.0f}  per-emp Rs {p['emp']:5.2f} | min {p['lo']} annual {worst:.1%}"
              f" | typical {p['typ']} monthly {margin(name, p['typ'], annual=False, pay=PAY_TYPICAL):.1%}"
              f" | max {p['hi']} {margin(name, p['hi'], annual=False):.1%}"
              f" | smallest bill Rs {p['a'] * p['lo'] + p['fee']:,}/mo{'' if worst >= TARGET else '  BELOW TARGET'}")

    print("\n2. Edge cases")
    r, c = customer("Starter", 3)
    print(f"  Starter with only 3 employees: billed for 10 -> Rs {r:,.0f}/mo, cost Rs {c:,.0f}, margin {(r - c) / r:.1%}")
    order = list(PLANS)
    for lo_plan, hi_plan in zip(order, order[1:]):
        top = customer(lo_plan, PLANS[lo_plan]["hi"], annual=False)[0]
        nxt = customer(hi_plan, PLANS[hi_plan]["lo"], annual=False)[0]
        print(f"  {lo_plan} at {PLANS[lo_plan]['hi']} Rs {top:,.0f} -> {hi_plan} at {PLANS[hi_plan]['lo']} Rs {nxt:,.0f}"
              f" (monthly; yearly discounts grow with the plan){'' if nxt > top else '  CHEAPER TO MOVE UP'}")
    r, c = customer("Basic", 10)
    print(f"  Basic with only 10 employees: billed for 50 -> Rs {r:,.0f}/mo, cost Rs {c:,.0f}, margin {(r - c) / r:.1%}")
    r, c = customer("Basic", 149)
    print(f"  Basic at its 149 cap: margin {(r - c) / r:.1%}; employee 150 needs Business (upgrade prompt)")
    for name, spec in (("Starter", (1, 4, 50)), ("Basic", (1, 4, 50)), ("Business", (2, 8, 100))):
        print(f"  {name} never asleep (should have bought Always on): {margin(name, PLANS[name]['lo'], srv=server(*spec, awake=1.0)):.1%}")
    for name, price, spec in (("Starter/Basic", 1799, (1, 4, 50)), ("Business", 3499, (2, 8, 100))):
        extra = server(*spec, awake=1.0) - server(*spec)
        print(f"  Always on add-on {name}: Rs {price} vs extra server Rs {extra:,.0f} -> {(price * (1 - PAY_WORST) - extra * (1 + CONT)) / price:.1%}")
    for name, per_min, spec in (("Starter/Basic", 0.5, (1, 4)), ("Business", 1.0, (2, 8))):
        hour_cost = (spec[0] * OCPU_H + spec[1] * GB_H) * FX
        # worst pack: Rs 5,000 buys 5,750 credits (15% bonus)
        rev_h = per_min * 60 * 5000 / 5750
        print(f"  After-hours {name}: Rs {rev_h:.0f}/hour of credits vs Rs {hour_cost:.2f}/hour of server -> "
              f"{(rev_h * (1 - PAY_WORST) - hour_cost * (1 + CONT)) / rev_h:.1%}")
    print("  Mid-cycle seat add: charged pro-rata for the days left, cost is pro-rata too -> margin unchanged")
    print("  Seat removal: takes effect at renewal, never below the plan minimum -> no mid-term revenue drop")

    print("\n3. Business margin by scale (plan mix "
          + ", ".join(f"{k} {v:.0%}" for k, v in MIX.items()) + ")")
    for n in (10, 30, 100, 300, 1000):
        _, _, w = business(n)
        _, _, t = business(n, worst=False)
        _, _, unmit = business(n, ci="private_as_today")
        print(f"  {n:5} customers: fixed Rs {sum(fixed(n).values()):7,.0f}/mo | worst {w:6.1%} | typical {t:6.1%}"
              f" | worst if CI private and unmitigated {unmit:6.1%}")
    first = lambda target, worst=True: next(n for n in range(1, 2000) if business(n, worst)[2] >= target)
    print(f"  Business margin reaches 50% at {first(0.5)} customers worst case ({first(0.5, False)} typical), "
          f"55% at {first(0.55)} ({first(0.55, False)} typical)")

    print("\n4. Raising every price instead (worst-case business margin at 10 / 30 customers)")
    base = {k: (p["m"], p["a"], p["fee"], p["mfee"]) for k, p in PLANS.items()}
    for f in (1.0, 1.2, 1.4, 1.6, 2.0):
        for k, p in PLANS.items():
            p["m"], p["a"], p["fee"], p["mfee"] = (x * f for x in base[k])
        print(f"  x{f:.1f}: {business(10)[2]:6.1%} / {business(30)[2]:6.1%}  Basic 50 seats Rs "
              f"{PLANS['Basic']['a'] * 50 + PLANS['Basic']['fee']:,.0f}/mo (greytHR Essential, 50: Rs 2,495)")
    for k, p in PLANS.items():
        p["m"], p["a"], p["fee"], p["mfee"] = base[k]

    print("\n  Fixed costs at 30 customers:")
    for k, v in fixed(30).items():
        print(f"    {k:48} Rs {v:6,}")
