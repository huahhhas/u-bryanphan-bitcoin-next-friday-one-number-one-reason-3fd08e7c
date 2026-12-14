#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Live spot checked 2026-12-14: Coinbase BTC-USD $47,433.235,
CoinGecko $47,473. Call is a modest drift up into next Friday.
"""
import os

ENTRY = (
    "Bitcoin $48,240 next Friday: thin pre-holiday liquidity magnifies "
    "steady spot-ETF bids while crowded shorts get squeezed into the print."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
