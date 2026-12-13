import os

ENTRY = "BTC $46,850 next Friday (Dec 18): spot ETFs flipped back to $238M of Thu-Fri outflows after the Dec 9 Fed hike, removing the marginal bid."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
