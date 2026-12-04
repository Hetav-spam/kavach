"""Per-install pricing model (owner, 4 Dec 2026): one server per company, >= 50% profit after that server.

Worst case everywhere: renewal server prices, full storage + AI quotas on Gemini 3.8 Flash at the 2027 price,
overheads spread as at 10 companies, BillDesk worst card mix, annual discount, minimum seats.
Per-employee cost lines come from pricing-2026-12.md section 5. Run: python3 per_install.py
"""
import math

PAY_FEE = 0.0418      # BillDesk worst case incl. GST on the fee, % of ex-GST price
BAD_DEBT = 0.02
CONTINGENCY = 0.10
TARGET = 0.50

# per employee per month (₹): storage, AI classification, AI Q&A, support+onboarding, overheads at 10 companies
TIERS = {
    #             price  annual  min  max   server (Hostinger renewal, India)        storage AI    Q&A    support over
    "Starter":    (39,   35,     50,  200,  ("KVM 1: 1 vCPU, 4 GB, 50 GB", 999),    0.77,   1.85, 0.00,  1.88,  4.87),
    "Business":   (79,   67,     75,  1000, ("KVM 2: 2 vCPU, 8 GB, 100 GB", 1199),  1.54,   3.70, 7.26,  2.25,  4.87),
    "Enterprise": (129,  110,    300, 3000, ("KVM 4: 4 vCPU, 16 GB, 200 GB", 2399), 3.08,   7.39, 14.52, 2.46,  4.87),
}
SERVER_EXTRA = 300  # per install: off-site backup runner share, uptime/alerts, provisioning + updates time (assumption)


def margin(seat_price, seats, fee, server, per_emp):
    revenue = seat_price * seats + fee
    costs = (server + SERVER_EXTRA + per_emp * seats) * (1 + CONTINGENCY) + revenue * (PAY_FEE + BAD_DEBT)
    return (revenue - costs) / revenue


def min_fee(seat_price, seats, server, per_emp):
    """Smallest monthly platform fee (rounded up to ₹x99) that reaches TARGET."""
    fee = 0
    while margin(seat_price, seats, fee, server, per_emp) < TARGET:
        fee += 100
    return max(fee - 1, 0) if fee else 0


if __name__ == "__main__":
    print(f"{'Tier':<11} {'server':>6} {'fee/mo':>7}  margin@min(annual)  @typical(monthly)")
    for name, (p, pa, lo, hi, (srv_name, srv), *lines) in TIERS.items():
        per_emp = sum(lines)
        fee = min_fee(pa, lo, srv, per_emp)
        typical = {"Starter": 80, "Business": 250, "Enterprise": 700}[name]
        print(f"{name:<11} {srv:>6} {fee:>7}  {margin(pa, lo, fee, srv, per_emp):>6.1%} at {lo} seats   "
              f"{margin(p, typical, fee, srv, per_emp):>6.1%} at {typical}   ({srv_name})")
