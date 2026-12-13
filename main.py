"""Bitcoin Next Friday: one number, one reason.

Call: $46,850 for Friday Dec 18, 2026, slightly below the ~$47,681 print on
Dec 13. The single reason is flow: U.S. spot BTC ETFs flipped back to about
$238M of outflows across Thu-Fri after the Dec 9 Fed hike, so the marginal
bid that supported the prior week's inflow streak is gone into next Friday.
"""

import os

ENTRY = "BTC $46,850 next Friday (Dec 18): spot ETFs flipped back to $238M of Thu-Fri outflows after the Dec 9 Fed hike, removing the marginal bid."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
