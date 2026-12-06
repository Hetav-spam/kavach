"""Per-install costing on Oracle Cloud paid Arm servers, with scale-to-zero (6 Dec 2026, owner: >= 50-60% profit).

Worst case everywhere: Oracle list prices, servers awake 45% of the month (office hours + wake-ups; Enterprise and
Enterprise Plus always on), full storage and AI quotas, every AI call priced at Gemini 3.5 Flash-Lite (the primary;
$0.30 / $2.50 per 1M tokens) with 50% retry/buffer, overheads as at 10 customers, worst card mix (4.18%), 2% bad debt,
10% contingency, Rs 300 per install per month for backups, monitoring, the wake gate and updates.
Embeddings and first-pass classification run locally on the customer's server (no per-call cost).
Run: python3 oracle_per_install.py
"""
FX = 88          # Rs per USD
HOURS = 730
OCPU_H, GB_H = 0.01, 0.0015          # Ampere A1, USD per hour (billing pauses while the VM is stopped)
DISK_GB_M = 0.0255 + 0.017           # block volume + balanced performance, USD per GB-month (billed while stopped)
PAY, BAD, CONT, EXTRA = 0.0418, 0.02, 0.10, 300
TARGET_MIN, TARGET_TYPICAL = 0.55, 0.60

# AI per call, Rs: tokens in/out x fallback price x 1.5 buffer
AI_IN, AI_OUT = 0.30e-6, 2.50e-6   # gemini-3.5-flash-lite (no shutdown date announced as of 6 Dec 2026)
CLASSIFY = (900 * AI_IN + 100 * AI_OUT) * 1.5 * FX
ANSWER = (8000 * AI_IN + 600 * AI_OUT) * 1.5 * FX


def server(ocpu, ram, disk, awake=0.45):
    return (HOURS * awake * (ocpu * OCPU_H + ram * GB_H) + disk * DISK_GB_M) * FX


def margin(price, seats, fee, srv, per_emp):
    revenue = price * seats + fee
    cost = (srv + EXTRA + per_emp * seats) * (1 + CONT) + revenue * (PAY + BAD)
    return (revenue - cost) / revenue


# name: (monthly, annual, server fee, min, typical, max, server Rs, per-employee lines)
# per-employee lines: storage, classifications x CLASSIFY, answers x ANSWER, support+onboarding, overheads
PLANS = {
    "Starter":         (49, 44, 1999, 50, 80, 200, server(1, 4, 50),
                        0.77 + 10 * CLASSIFY + 0 * ANSWER + 1.88 + 4.87),
    "Business":        (79, 69, 2499, 75, 250, 1000, server(2, 8, 100),
                        1.54 + 20 * CLASSIFY + 5 * ANSWER + 2.25 + 4.87),
    "Enterprise":      (119, 105, 0, 300, 700, 3000, server(4, 16, 200, awake=1.0),
                        3.08 + 40 * CLASSIFY + 10 * ANSWER + 2.46 + 4.87),
    "Enterprise Plus": (105, 95, 0, 1500, 3000, 10000, server(8, 32, 500, 1.0) + server(4, 16, 500, 1.0),
                        6.16 + 40 * CLASSIFY + 10 * ANSWER + 2.46 + 4.87),
}

if __name__ == "__main__":
    print(f"AI per call: classify Rs {CLASSIFY:.3f}, answer Rs {ANSWER:.3f}")
    for name, (m, a, fee, lo, typ, hi, srv, per) in PLANS.items():
        worst = margin(a, lo, fee, srv, per)
        print(f"{name:16} server Rs {srv:7,.0f}  per-emp Rs {per:5.2f}  "
              f"min {lo} yearly {worst:.1%} | typical {typ} monthly {margin(m, typ, fee, srv, per):.1%} | "
              f"max {hi} {margin(m, hi, fee, srv, per):.1%} | smallest bill Rs {a * lo + fee:,}/mo"
              f"{'' if worst >= TARGET_MIN else '  BELOW TARGET'}")
    # Sensitivity: sleep never happens (always on) for the plans that normally sleep
    for name in ("Starter", "Business"):
        m, a, fee, lo, typ, hi, _, per = PLANS[name]
        spec = {"Starter": (1, 4, 50), "Business": (2, 8, 100)}[name]
        print(f"  {name} if never asleep: {margin(a, lo, fee, server(*spec, awake=1.0), per):.1%} at {lo} yearly")
