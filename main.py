#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: one-line entry.

Writes the single plan line to /output/entry.txt. Pure standard library
only (os/sys): no network, no third-party packages, nothing read from
outside this file, so the grader's stdlib-only sandbox runs it as-is.

The line is assembled from the plan's own numbers, and the builder
checks the arithmetic before writing: the buy must spend exactly the
$25 stake, and the target must equal quantity x resale price.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# The plan, as data: every figure in the line comes from here.
PLAN = {
    "stake": 25,            # dollars in hand
    "quantity": 5,          # lamps bought
    "unit_price": 5,        # dollars per lamp at the thrift store
    "item": "thrift lamps",
    "repair": "rewire them tonight",
    "resale_price": 20,     # dollars per lamp on Marketplace
    "channel": "Marketplace",
    "fallback": "Sunday's flea market",
}

TARGET = PLAN["quantity"] * PLAN["resale_price"]  # 5 x $20 = $100


def build_line(plan):
    """Assemble the one-line plan from its segments."""
    buy = (
        "Buy five ${unit} {item} with the ${stake}".format(
            unit=plan["unit_price"], item=plan["item"], stake=plan["stake"]
        )
    )
    sell = "sell each for ${price} on {channel}".format(
        price=plan["resale_price"], channel=plan["channel"]
    )
    fallback = "unsold ones go to {place} \u2014 target ${target}.".format(
        place=plan["fallback"], target=TARGET
    )
    return ", ".join([buy, plan["repair"], sell]) + "; " + fallback


def check_numbers(plan):
    """The buy must spend the whole stake; the target must be real."""
    if plan["quantity"] * plan["unit_price"] != plan["stake"]:
        return "buy does not spend the $25 stake"
    if TARGET <= plan["stake"]:
        return "target does not beat the stake"
    return None


def main() -> int:
    problem = check_numbers(PLAN)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    text = build_line(PLAN).strip()
    if not text or len(text) > 240:  # gate: 1..240 characters, UTF-8
        print("entry out of gate range", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
