"""Advent of Code 2026 — Day 2: Fulminating Farmland.

Waypoints repeat ``roygbv`` forever; the robot starts on red and each
instruction sends it to the *next* waypoint of that colour, 1..6 steps ahead.

Part 1 sums the hops. Part 2 needs no simulation at all, because the greedy
schedule collapses to a closed form:

* A hop to the robot's own colour is the only hop worth 6, so greedy drains
  the current colour completely before it leaves it.
* Once that colour is gone, the best hop is to the colour one *behind* it
  (5 steps), then two behind (4), and so on. Starting from red, greedy
  therefore visits the colours as blocks in order r, v, b, g, y, o.
* Give each colour a depth in that order (r=0, v=1, ..., o=5). Every repeat
  within a block costs 6, and a move from depth a to a deeper b costs
  6 - (b - a). The differences telescope, leaving

      longest = 6 * len(program) - deepest colour present.

``greedy`` below is a literal transcription of the Elves' rule, kept as the
oracle the closed form is checked against, exhaustively, in the doctests.

Usage:  python ai_code.py [input.txt]
Tests:  python -m doctest ai_code.py
"""

import sys
from collections import Counter
from functools import partial
from pathlib import Path

COLORS = "roygbv"
START = COLORS[0]
CYCLE = len(COLORS)
INDEX = {color: i for i, color in enumerate(COLORS)}


def hop(here: str, there: str) -> int:
    """Steps from a waypoint of colour here to the next one of colour there.

    >>> hop("r", "o"), hop("r", "v"), hop("o", "r"), hop("r", "r")
    (1, 5, 5, 6)
    """
    return (INDEX[there] - INDEX[here] - 1) % CYCLE + 1


def distance(program: str) -> int:
    """Total distance travelled by running program from a red waypoint.

    >>> [distance(p) for p in ("obbvb", "roygbv", "vbgyor", "vvvvvv")]
    [16, 11, 30, 35]
    """
    return sum(map(hop, START + program, program))


def greedy(program: str) -> str:
    """Rearrange program exactly as the Elves describe: always take the farthest hop.

    Distances from one waypoint to the six colours are 1..6, all distinct,
    so the choice is never ambiguous.

    >>> greedy("rybryb"), greedy("vrvbvg")
    ('rrbbyy', 'rvvvbg')
    """
    left, here, route = Counter(program), START, []
    while left:
        here = max(left, key=partial(hop, here))
        route.append(here)
        left -= Counter(here)
    return "".join(route)


def longest(program: str) -> int:
    """Distance of the greedy rearrangement, in closed form (see module docstring).

    >>> [longest(p) for p in ("rybryb", "vrvbvg", "groovyyoyo", "roygbv" * 3, "")]
    [32, 33, 55, 103, 0]

    Agrees with the literal greedy on every program of up to five instructions:

    >>> from itertools import product
    >>> all(longest(p) == distance(greedy(p))
    ...     for n in range(6) for p in map("".join, product(COLORS, repeat=n)))
    True
    """
    return CYCLE * len(program) - max((-INDEX[c] % CYCLE for c in set(program)), default=0)


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    program = path.read_text().strip()
    if stray := set(program) - set(COLORS):
        sys.exit(f"unknown colours in program: {''.join(sorted(stray))}")
    print(f"Part 1: {distance(program)}")
    print(f"Part 2: {longest(program)}")


if __name__ == "__main__":
    main()
