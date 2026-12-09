#!/usr/bin/env python3
"""Solana lowest-price prediction for the next 24 hours.

Writes one line to /output/entry.txt (the kit's gate: UTF-8 text,
1-180 characters, not only whitespace).

The call is a fixed constant chosen at build time from market data
checked on 2026-12-08 ~22:20 CST (CoinGecko/CoinGlass/Finnhub):
  - SOL trading near $59.84-$60.45, 24h range $58.62-$62.25
  - 24h low $58.68-$58.72; Dec 7 low $58.94; Dec 6 low $56.49
  - Dec 5 flushed to $53.02; SOL down ~17% over the past 7 days
    and ~30% over the past month; Dec 5 low $53.02 is the week's
    flush level, Dec 6 low $56.49 the nearest swing low below price

Call: $56.25. The slide breaks the Dec 6 low of $56.49 - a level a
trader can actually act on, not a hedge and not a range.

The program is fully deterministic: no clock, no network, no
randomness, no input files. It always writes the same bytes.
"""

import os
import sys

# The prediction line. One exact number, one concrete reason.
PREDICTION = (
    "$56.25 - SOL's lowest in the next 24 hours: down 17% this week, "
    "the Dec 5 flush hit $53.02, and the slide breaks the Dec 6 low "
    "of $56.49."
)

# The harness runs the entry in a sandbox where /output exists.
# OUTPUT_PATH is honoured only so the entry can be verified locally
# into a scratch directory; the default is the kit's output path.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = PREDICTION
    if not (1 <= len(text) <= 180):
        print(f"prediction is {len(text)} chars, outside the 1-180 gate",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("prediction is blank", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
