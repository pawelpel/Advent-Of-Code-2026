"""Advent of Code 2026 — Day 3: Foggy Forest.

Count squares whose four corners are all trees. Part 1 wants grid-aligned
squares only; part 2 accepts any rotation. Both parts fall out of one search.

The key idea: a square is fully determined by one of its diagonals.

    Pick two trees a and c as opposite corners. Let
        middle = (a + c) / 2          the centre of the square
        half   = (c - a) / 2          from the centre to corner c
    The other two corners sit a quarter turn away from the centre:
        b, d = middle ± rotate90(half),   where rotate90(x, y) = (-y, x)

So for every pair of trees we compute b and d and look them up in a set:
O(trees²) pairs with two O(1) lookups each, no geometry search needed.

Two small facts finish the job:

* b and d land on grid points only when dx + dy is even (dx, dy being the
  diagonal's offset), so odd pairs are skipped before any lookup.
* A square is grid-aligned exactly when its diagonal runs at 45°,
  i.e. |dx| == |dy|. That is part 1's filter over part 2's squares.

Every square has two diagonals, so the search meets each square twice.

Usage:  python ai_code.py [input.txt]
Tests:  python -m doctest ai_code.py
"""

import sys
from collections.abc import Iterator
from itertools import combinations
from pathlib import Path

type Point = tuple[int, int]

TREE = "#"


def parse_trees(text: str) -> set[Point]:
    """(x, y) of every tree on the map."""
    return {
        (x, y)
        for y, row in enumerate(text.splitlines())
        for x, cell in enumerate(row)
        if cell == TREE
    }


def square_diagonals(trees: set[Point]) -> Iterator[Point]:
    """Yield the diagonal (dx, dy) of every square, once per diagonal (so twice per square)."""
    for (ax, ay), (cx, cy) in combinations(trees, 2):
        dx, dy = cx - ax, cy - ay
        if (dx + dy) % 2:
            continue  # the other corners would fall between grid points
        # Corners b, d = middle ± rotate90(half), with everything doubled to stay in integers.
        b = ((ax + cx - dy) // 2, (ay + cy + dx) // 2)
        d = ((ax + cx + dy) // 2, (ay + cy - dx) // 2)
        if b in trees and d in trees:
            yield dx, dy


def count_squares(text: str) -> tuple[int, int]:
    """(grid-aligned squares, squares at any rotation) on the map.

    >>> count_squares("#.#.#\\n.....\\n#.#.#\\n.....\\n#.#.#")
    (5, 6)
    >>> count_squares("#.###\\n.##.#\\n##.##\\n.#.#.\\n.##.#")
    (1, 5)
    >>> count_squares("..#....\\n....#..\\n.#....#\\n...#...\\n#....#.\\n..#....\\n....#..")
    (0, 6)
    >>> count_squares("\\n".join(["#####"] * 5))[0]
    30
    >>> count_squares("\\n".join(["#######"] * 7))[1]
    196
    """
    diagonals = list(square_diagonals(parse_trees(text)))
    aligned = sum(abs(dx) == abs(dy) for dx, dy in diagonals)
    return aligned // 2, len(diagonals) // 2


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    aligned, any_rotation = count_squares(path.read_text())
    print(f"Part 1: {aligned}")
    print(f"Part 2: {any_rotation}")


if __name__ == "__main__":
    main()
