#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line: an exact BTC USD call for Friday Dec 18, 2026 plus the
single market reason behind it. Grounded in the live spot print of
$47,550 on 2026-12-14 (CoinGecko, -0.43% over 24h; Coinbase $47,561),
down from about $47,681 on Dec 13, after U.S. spot BTC ETFs flipped to
heavy Thu-Fri outflows following the Dec 9 Fed hike.
"""
import os

ENTRY = (
    "Bitcoin closes Friday Dec 18 at $46,920 \u2014 spot ETFs flipped "
    "to heavy outflows after the Dec 9 Fed hike, removing the "
    "marginal bid into a soft, thin week."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
