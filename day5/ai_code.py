"""Advent of Code 2026 — Day 5: Rhythmic Factory.

Each microwave button is just a function: number in, number out.
We turn every button label into such a function, then explore which numbers
the screen can show, starting from 0.

    [A]     append digits A      123 -> 123A   (0 -> A, int() drops the leading 0)
    [*A]    multiply by A
    [/A]    floor-divide by A
    [A->B]  replace text A by B  101 -> 808 for [1->8]
    [oct]   show octal digits    123 -> 173
    [bksp]  drop last digit      26 -> 2 -> 0 -> 0

Doing the digit tricks on strings and converting back with int() handles
the "screen shows 0" special cases for free: "0" + "3" -> 3, and a replace
that yields "00" just becomes 0.

The search is a plain breadth-first search, one layer per button press:

    layer 0: {0}
    layer 1: every number one press away from layer 0
    ...

Part 1 stops after three layers.
Part 2 adds the four-digit screen: a press that would go past 9999 does
nothing, so the screen never leaves 0..9999. With at most 10 000 values the
search is guaranteed to run out of new numbers, and we stop when it does.

Usage:  python ai_code.py [input.txt]
Tests:  python -m doctest ai_code.py
"""

import math
import re
import sys
from collections.abc import Callable
from pathlib import Path

Button = Callable[[int], int]

EXAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def make_button(label: str) -> Button:
    """Turn a label such as "*9" or "1->9" into the function it performs.

    >>> [make_button(label)(123) for label in ["4", "*11", "/7", "2->0", "oct", "bksp"]]
    [1234, 1353, 17, 103, 173, 12]
    >>> make_button("3")(0), make_button("0->8")(0), make_button("bksp")(7)
    (3, 8, 0)
    """
    if label == "oct":
        return lambda value: int(f"{value:o}")
    if label == "bksp":
        return lambda value: value // 10
    if label.startswith("*"):
        return lambda value: value * int(label[1:])
    if label.startswith("/"):
        return lambda value: value // int(label[1:])
    if "->" in label:
        old, new = label.split("->")
        return lambda value: int(str(value).replace(old, new))
    return lambda value: int(f"{value}{label}")


def parse(text: str) -> list[Button]:
    return [make_button(label) for label in re.findall(r"\[(.*?)\]", text)]


def reachable(
    buttons: list[Button], max_presses: float = math.inf, max_value: float = math.inf
) -> set[int]:
    """Every number reachable from 0, optionally limited in presses and screen size.

    >>> sum(reachable(parse(EXAMPLE), max_presses=3))
    4268
    >>> sum(reachable(parse(EXAMPLE), max_value=9999))
    35332647
    """
    seen = {0}
    frontier = {0}
    presses = 0
    while frontier and presses < max_presses:
        presses += 1
        next_values = {press(value) for value in frontier for press in buttons}
        # a press that would overflow the screen does nothing, so it only gives back
        # the value we already had: we can simply drop it
        frontier = {value for value in next_values if value <= max_value} - seen
        seen |= frontier
    return seen


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    buttons = parse(path.read_text())
    print(f"Part 1: {sum(reachable(buttons, max_presses=3))}")
    print(f"Part 2: {sum(reachable(buttons, max_value=9999))}")


if __name__ == "__main__":
    main()
