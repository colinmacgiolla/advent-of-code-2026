#!/usr/bin/env python3
"""Read integers from input.txt, count frequencies, multiply the 3 most
frequent elements together, and print the result."""

from collections import Counter
from pathlib import Path
from math import prod

INPUT_FILE = Path(__file__).parent / "input.txt"


def main() -> None:
    numbers = [int(line.strip()) for line in INPUT_FILE.read_text().splitlines() if line.strip()]
    counts = Counter(numbers)
    top3 = [value for value, _ in counts.most_common(3)]
    result = prod(top3)
    #print(f"Frequencies: {dict(counts.most_common())}")
    print(f"Part 1 - Top 3 most frequent: {top3}")
    print(f"Part 1 - Product: {result}")

    bottom3 = [value for value, _ in counts.most_common()[-3:]]
    result = prod(bottom3)
    print(f"Part 2 - Bottom 3 least frequent: {bottom3}")
    print(f"Part 2 - Product: {result}")


if __name__ == "__main__":
    main()
