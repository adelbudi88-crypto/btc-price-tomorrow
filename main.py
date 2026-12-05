#!/usr/bin/env python3
"""One exact Bitcoin price call, one sentence of reasoning.

Build-time call (live CoinGecko levels, builder pull 6 Dec 02:20 WIB):
spot $43,363, 24h low $41,034, 24h high $48,819. The call sits between
the reclaimed $42,500 level and the $44,046 intraday rejection, below
the densest field cluster ($44.0k-$44.9k) — lesson #96, #117.

Writes the call to /output/entry.txt with no trailing newline.
No network access, no arguments, deterministic.
"""

import os

PRICE = "$43,825"
CLOSE = "7 Dec 00:00 UTC close"
REASON = (
    "the bounce reclaims the lost $42,500 level but stalls under "
    "the $44,046 intraday rejection as sellers fade the Sunday close."
)

ENTRY = f"{PRICE} at the {CLOSE}: {REASON}"


def main() -> None:
    assert 1 <= len(ENTRY.encode("utf-8")) <= 280, "entry outside 1-280 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
