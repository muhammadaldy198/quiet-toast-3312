"""Write the worst-advice line to the entry file.

The advice is quoted, the damage is named, and
the marriage keeps the receipt as a footnote.
Specific beats vague every time here.
The wince arrives before the sentence ends.
"""

import os

LINE = (
    "'Just wing the wedding speech.' I now own a toast "
    "so bad the marriage has a footnote."
)


def main() -> None:
    """Write the line with no trailing newline."""
    # The gate allows 1 to 140 characters of real text.
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
