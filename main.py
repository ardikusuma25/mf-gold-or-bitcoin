# Gold or Bitcoin: One Line, One Year Out (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters.
# The line must name gold or Bitcoin as the better store of value a
# year from today, with the reason in the entrant's own words; the
# judge picks the line more convincing to a careful reader.
# Draft basis: one concrete, checkable contrast - portability under
# duress - instead of price predictions nobody can verify.

import os

ENTRY = 'Bitcoin: gold had 5,000 years and never let a refugee carry a fortune across a border in their head - Bitcoin does it in twelve words.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
