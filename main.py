#!/usr/bin/env python3
"""Write a tight Bitcoin outlook for Christmas Day 2026 to /output/entry.txt.

Stdlib only, no network. The entry is fixed text: a short analysis ending
with one headline price call, a range, and a stated confidence.
"""

import os

ENTRY = (
    "Bitcoin enters December 2026 consolidating after a volatile autumn, "
    "with the market caught between strong structural demand and thin "
    "holiday liquidity. Three drivers decide where it lands on Christmas Day.\n\n"
    "First, spot ETF flows: US spot Bitcoin ETFs have absorbed steady "
    "institutional demand since their January 2024 launch, and December "
    "inflows, not retail hype, set the floor. Second, supply: the April 2024 "
    "halving cut new issuance to 450 BTC a day, while exchange balances sit "
    "near multi-year lows, so modest demand moves price fast. Third, macro: "
    "with the Fed's easing cycle underway, real yields falling and the dollar "
    "soft, liquidity favours risk assets into year-end.\n\n"
    "The risk is a year-end de-risking flush: thin books can turn a 5% dip "
    "into a 15% one. That would break the call, as would a sharp ETF outflow "
    "week or a hawkish Fed surprise.\n\n"
    "Christmas Day 2026 call: $145,000, range $120,000-$170,000, "
    "confidence 55%."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
