#!/usr/bin/env python3
"""Walk the endlessly repeating map 'roygbv'.

Each character of the target file is a search target. Starting at map
index 0, move forward to the next occurrence of each target, counting
the steps taken, and print the total.

Usage: solve.py [targets-file]   (default: input.txt next to this file)
"""

import sys
from collections import Counter
from itertools import permutations
from pathlib import Path

MAP = "roygbv"
PERIOD = len(MAP)


def walk(targets: str) -> int:
    pos = 0
    steps = 0
    for target in targets:
        if target not in MAP:
            raise ValueError(f"target {target!r} is not in the map {MAP!r}")
        p = MAP.index(target)  # each map char occurs exactly once per period
        d = (p - pos) % PERIOD
        if d == 0:
            d = PERIOD  # "next" match is strictly after the current position
        steps += d
        pos += d
    return steps


def max_walk(targets: str) -> tuple[int, str]:
    """Rearrange targets to maximise the total distance travelled.

    After each step the walker sits on the target's map index, so a step
    costs PERIOD - gap where gap = (prev - target) mod PERIOD. Grouping
    equal characters into one block each minimises the number of non-zero
    gaps; the best block order is found by trying all permutations
    (at most 6! = 720).
    """
    counts = Counter(targets)
    blocks = sorted({MAP.index(c) for c in counts})
    best_loss = None
    best_order: tuple[int, ...] = ()
    for order in permutations(blocks):
        prev = 0  # walker starts at map index 0
        loss = 0
        for p in order:
            loss += (prev - p) % PERIOD
            prev = p
        if best_loss is None or loss < best_loss:
            best_loss = loss
            best_order = order
    rearranged = "".join(MAP[p] * counts[MAP[p]] for p in best_order)
    return PERIOD * len(targets) - best_loss, rearranged


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "input.txt"
    targets = path.read_text().strip()
    #print(f"Part 1 - Targets ({path.name}): {targets!r}")
    print(f"Part 1 - Total steps: {walk(targets)}")
    best, rearranged = max_walk(targets)
    #print(f"Part 2 - Rearranged: {rearranged}")
    print(f"Part 2 - Max steps: {best}")


if __name__ == "__main__":
    main()
