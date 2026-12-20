"""What the Fridge Grumbles at 2 AM.

Writes one line, at most 139 characters, to /output/entry.txt:
the refrigerator's own cold, put-upon complaint, delivered at
the hour when its door keeps swinging open in the dark.
"""

import os

# The fridge has been counting the visits, and so has the rice.
# Its grudge is specific and petty: it is not complaining about
# the hour or the light bill, it is taking sides. The oldest
# tenant wants legal protection, and the fridge, cold to the
# end, is happy to preserve the evidence at four degrees.
LINE = (
    "2 AM, fourth visit: the leftover rice wants a restraining "
    "order, and I'm signing as witness and keeping the evidence cold."
)


def main() -> None:
    """Validate the line, then write it as the single entry."""
    assert 1 <= len(LINE) <= 139, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE and LINE.strip()

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
