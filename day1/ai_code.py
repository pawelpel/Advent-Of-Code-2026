"""Advent of Code 2026 — Day 1.

Part 1: product of the K most frequent values.
Part 2: product of the K least frequent values.

Count once, sort once: both answers are read off the two ends of the same
frequency ranking. A tie straddling the cut would make "the K most/least
common" ill-defined, so it is reported instead of silently resolved by
insertion order.

Usage:  python ai_code.py [input.txt]
Tests:  python -m doctest ai_code.py
"""

import sys
from collections import Counter
from collections.abc import Iterable
from math import prod
from pathlib import Path

K = 3

type Ranking = list[tuple[int, int]]  # (value, count), most frequent first


def rank(values: Iterable[int]) -> Ranking:
    """Rank distinct values by frequency, most frequent first.

    >>> rank([4, 2, 4, 9, 2, 4])
    [(4, 3), (2, 2), (9, 1)]
    """
    return Counter(values).most_common()


def head(ranking: Ranking, k: int = K) -> list[int]:
    """Return the first k values of ranking, refusing an ambiguous cut.

    >>> head([(5, 3), (7, 2), (1, 1)], 2)
    [5, 7]
    >>> head([(5, 3), (7, 2), (1, 2)], 2)
    Traceback (most recent call last):
    ...
    ValueError: count 2 is tied across the cut at k=2
    >>> head([(5, 3)], 2)
    Traceback (most recent call last):
    ...
    ValueError: need 2 distinct values, got 1
    """
    if len(ranking) < k:
        raise ValueError(f"need {k} distinct values, got {len(ranking)}")
    if k < len(ranking) and ranking[k - 1][1] == ranking[k][1]:
        raise ValueError(f"count {ranking[k][1]} is tied across the cut at k={k}")
    return [value for value, _ in ranking[:k]]


def solve(values: Iterable[int], k: int = K) -> tuple[int, int]:
    """Return (product of k most common, product of k least common).

    >>> solve([1, 1, 1, 2, 2, 3, 5, 5, 5, 5, 7, 7, 7, 7, 7], k=2)
    (35, 6)
    """
    ranking = rank(values)
    return prod(head(ranking, k)), prod(head(ranking[::-1], k))


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    most, least = solve(map(int, path.read_text().split()))
    print(f"Part 1: {most}")
    print(f"Part 2: {least}")


if __name__ == "__main__":
    main()
