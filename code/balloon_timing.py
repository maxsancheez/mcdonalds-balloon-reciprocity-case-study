"""
Balloon timing model: same gift, same cost, different moment.

Three parts:
  1. Unit economics: what a "gift first" lift is worth per family vs. the gift's cost.
  2. Timing curve: how much reciprocity is left by the time the family orders.
  3. Noise check: how often a small store-level test shows a 25% gap by luck alone.

Standard library only. Every number marked "illustrative" is a dial, not evidence.
Run: python3 balloon_timing.py
"""

import math
import random
import statistics

# ---------- 1. Unit economics ----------

BASE_CHECK = 12.00      # avg family check in USD (illustrative)
BALLOON_COST = 0.15     # cost of one balloon (illustrative)
KIDS_PER_FAMILY = 1.5   # balloons handed out per family (illustrative)
FAMILIES_PER_DAY = 120  # family visits per store per day (illustrative)
FOOD_MARGIN = 0.30      # contribution margin on extra food (illustrative)

# Lift scenarios: reported number, a single peer-reviewed field result, and a skeptic's guess.
SCENARIOS = {
    "Cialdini/Martin & Mankin (reported, +25%)": 0.25,
    "Friedman & Rahman 2011 (yogurt gift vs greeting only, +24%)": 10.41 / 8.39 - 1,
    "Friedman & Rahman 2011 (key chain vs greeting only, +12%)": 9.39 / 8.39 - 1,
    "Skeptic (+5%)": 0.05,
}


def unit_economics():
    print("1) Same balloon, two timings. Daily numbers for one store")
    gift_cost = BALLOON_COST * KIDS_PER_FAMILY * FAMILIES_PER_DAY
    print(f"   balloon spend/day: ${gift_cost:,.2f} (identical for 'before' and 'after')")
    for name, lift in SCENARIOS.items():
        extra_rev = BASE_CHECK * lift * FAMILIES_PER_DAY
        extra_profit = extra_rev * FOOD_MARGIN - gift_cost
        breakeven = gift_cost / (FOOD_MARGIN * BASE_CHECK * FAMILIES_PER_DAY)
        print(f"   {name}")
        print(f"      extra revenue/day ${extra_rev:,.2f}  "
              f"profit after balloons ${extra_profit:,.2f}  "
              f"(break-even lift {breakeven:.2%})")
    print()


# ---------- 2. Timing curve ----------
# Burger et al. 1997, Exp. 1: compliance 93.8% right after a favor,
# 75.8% one week later, 65.6% with no favor. We fit a simple exponential
# decay of the *extra* compliance and ask how much is left at a given delay.

IMMEDIATE, ONE_WEEK, CONTROL = 0.938, 0.758, 0.656
EXTRA_NOW = IMMEDIATE - CONTROL
EXTRA_WEEK = ONE_WEEK - CONTROL
HALF_LIFE_DAYS = 7 * math.log(2) / math.log(EXTRA_NOW / EXTRA_WEEK)


def remaining_pull(delay_days):
    return EXTRA_NOW * 0.5 ** (delay_days / HALF_LIFE_DAYS)


def timing_curve():
    print("2) How much 'I owe you' is left when the next buying decision comes")
    print(f"   fitted half-life of the extra pull: {HALF_LIFE_DAYS:.1f} days "
          f"(from Burger et al. 1997)")
    moments = [
        ("balloon at the door, order 2 min later", 2 / 1440, True),
        ("balloon at exit, next visit in 3 days", 3, True),
        ("balloon at exit, next visit in 14 days", 14, True),
        ("balloon at exit, no purchase left today", 0, False),
    ]
    for label, days, purchase_ahead in moments:
        pull = remaining_pull(days) if purchase_ahead else 0.0
        share = pull / EXTRA_NOW
        print(f"   {label:<42} {share:6.1%} of the full effect")
    print()


# ---------- 3. Noise check ----------
# "Half the locations" got the balloon first (Influence at Work's deck says 8 vs 8
# restaurants for the series of tests). If only a handful of stores
# are in each arm, store-to-store differences alone can look like a big effect.

STORE_CV = 0.15        # store-to-store spread in avg check (illustrative)
FAMILY_CV = 0.60       # family-to-family spread within a store (illustrative)
FAMILIES_PER_STORE = 300
TRIALS = 4000


def simulate_gap(stores_per_arm, true_lift, rng):
    def arm(lift):
        store_means = []
        for _ in range(stores_per_arm):
            store_base = BASE_CHECK * max(0.2, rng.gauss(1, STORE_CV)) * (1 + lift)
            # mean of FAMILIES_PER_STORE draws ~ normal with shrunken spread
            sd = store_base * FAMILY_CV / math.sqrt(FAMILIES_PER_STORE)
            store_means.append(rng.gauss(store_base, sd))
        return statistics.mean(store_means)
    after, before = arm(0.0), arm(true_lift)
    return before / after - 1


def noise_check():
    rng = random.Random(42)
    print("3) How often does a store-level test show a gap of 25%+ ?")
    print(f"   {'stores/arm':>10} | {'true lift 0%':>12} | {'true lift 5%':>12} | {'true lift 25%':>13}")
    for k in (1, 2, 4, 8, 10, 30):
        row = []
        for lift in (0.0, 0.05, 0.25):
            hits = sum(simulate_gap(k, lift, rng) >= 0.25 for _ in range(TRIALS))
            row.append(hits / TRIALS)
        print(f"   {k:>10} | {row[0]:>12.1%} | {row[1]:>12.1%} | {row[2]:>13.1%}")
    print()


if __name__ == "__main__":
    unit_economics()
    timing_curve()
    noise_check()
