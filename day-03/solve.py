#!/usr/bin/env python3
"""Count squares whose four corners are all '#' in a '.'/'#' grid.

Part 1 counts only grid-aligned (axis-parallel) squares. Part 2 also
allows rotated squares: any four '#' cells forming a square of any
orientation on the lattice. Squares may be nested inside each other,
and a lone '#' does not count (its corners would coincide).

Usage: solve.py [grid-file]   (default: input.txt next to this file)
"""

import sys
from pathlib import Path


def read_points(grid: list[str]) -> list[tuple[int, int]]:
    return [
        (r, c)
        for r, line in enumerate(grid)
        for c, ch in enumerate(line)
        if ch == '#'
    ]


def count_axis_aligned(points: list[tuple[int, int]]) -> int:
    point_set = set(points)
    total = 0
    # Take each pair of points as the top-left / bottom-right diagonal
    # of a candidate square and check the other two corners.
    for i, (r1, c1) in enumerate(points):
        for r2, c2 in points[i + 1:]:
            if r2 > r1 and c2 > c1 and r2 - r1 == c2 - c1:
                if (r1, c2) in point_set and (r2, c1) in point_set:
                    total += 1
    return total


def count_rotated(points: list[tuple[int, int]]) -> int:
    point_set = set(points)
    squares: set[frozenset] = set()
    # Take each pair of points as one side of a candidate square; the
    # other two corners are the side vector rotated by +/-90 degrees.
    # A frozenset of the four corners deduplicates each square once.
    for i, p in enumerate(points):
        r1, c1 = p
        for q in points[i + 1:]:
            r2, c2 = q
            dr, dc = r2 - r1, c2 - c1
            for vr, vc in ((-dc, dr), (dc, -dr)):
                a = (r1 + vr, c1 + vc)
                b = (r2 + vr, c2 + vc)
                if a in point_set and b in point_set:
                    squares.add(frozenset((p, q, a, b)))
    return len(squares)


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "input.txt"
    grid = [line for line in path.read_text().splitlines() if line]
    points = read_points(grid)
    print(f"Part 1 - Axis-aligned squares in {path.name}: {count_axis_aligned(points)}")
    print(f"Part 2 - Squares of any rotation in {path.name}: {count_rotated(points)}")


if __name__ == "__main__":
    main()
