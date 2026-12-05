"""Advent of Code 2026 — Day 4: Perilous Pier.

The printer repeats its instructions forever and cuts the output to length.
So giving it k instructions means: position i of the barcode gets
instruction number i % k. In other words, the printed barcode has period k.

That turns the question into: what is the smallest period k that the barcode
could have, given that "?" may stand for any color?

Checking one candidate period k is easy. Split the barcode into k groups by
position: group r holds positions r, r + k, r + 2k, ... (Python: barcode[r::k]).
One instruction prints every position in a group, so all the known colors in
a group must be the same color. A group made only of "?" can use any color.

    Example: barcode o??v???y, trying k = 5

    position 0 1 2 3 4 5 6 7
    color    o ? ? v ? ? ? y
    i % 5    0 1 2 3 4 0 1 2
    groups   r=0: o ?   r=1: ? ?   r=2: ? y   r=3: v   r=4: ?
    Every group has at most one known color, so k = 5 works.
    (k = 4 fails: group r=3 holds both v and y.)

We try k = 1, 2, 3, ... and return the first one that works. k = length of
the barcode always works (every group is a single position), so the search
always ends.

Part 2 is the same question for all lines joined into one long barcode.

Cost: a wrong k usually fails within its first few groups, so the search is
fast in practice (milliseconds for the full 20 000-character part 2 barcode).

Usage:  python ai_code.py [input.txt]
Tests:  python -m doctest ai_code.py
"""

import sys
from pathlib import Path

UNKNOWN = "?"


def can_repeat_every(barcode: str, k: int) -> bool:
    """True if k repeating instructions can print every known color of the barcode.

    >>> can_repeat_every("o??v???y", 5)
    True
    >>> can_repeat_every("o??v???y", 4)
    False
    """
    for r in range(k):
        known_colors = set(barcode[r::k]) - {UNKNOWN}
        if len(known_colors) > 1:
            return False  # one instruction cannot print two different colors
    return True


def fewest_instructions(barcode: str) -> int:
    """Shortest instruction list that reprints the barcode.

    >>> examples = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
    >>> [fewest_instructions(b) for b in examples]
    [3, 2, 5, 4, 1, 1]
    >>> fewest_instructions(
    ...     "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    ... )
    16
    """
    k = 1
    while not can_repeat_every(barcode, k):
        k += 1
    return k


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    barcodes = path.read_text().split()
    print(f"Part 1: {sum(fewest_instructions(b) for b in barcodes)}")
    print(f"Part 2: {fewest_instructions(''.join(barcodes))}")


if __name__ == "__main__":
    main()
