"""Write the Christmas Day Bitcoin call entry text to /output/entry.txt.

Title: Christmas Day Call: $52,000 After the Flush
"""

from pathlib import Path

TITLE = "Christmas Day Call: $52,000 After the Flush"

ENTRY_TEXT = (
    "BTC is near $47,095 on 7 Dec after plunging from above $61,000 to "
    "$40,782 on 6 Dec, the lowest since Jan 2024 and about two-thirds below "
    "Oct 2025's $126,000+ record. That pattern looks like a forced flush: $4.34B "
    "liquidated Saturday, 85.5% longs, 14-day RSI 13.2, neutral weekend "
    "funding\u2014crowded longs are largely gone. The drag is real: US spot "
    "ETFs lost $535.7M on 4 Dec and ~$1.8B in five sessions; quantum fears "
    "over ~2M self-custodied BTC with exposed keys and Standard Chartered's "
    "year-end target cut to $60,000 from $100,000 keep buyers cautious. "
    "Thin holiday liquidity into 25 Dec should let short-covering and "
    "bargain bids lift price, unless ETF outflows stay above $500M/day or "
    "BTC closes below $40,782. Christmas Day call: $52,000, range "
    "$46,000-$58,000, 45% confidence."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
