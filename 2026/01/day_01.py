"""
AOC 2026
--- Day 1: Dusty Shed ---
"""

import math
from collections import Counter


def solve() -> tuple[int, int]:
    with open("input.txt", encoding="utf-8") as fp:
        data = Counter([int(x) for x in fp.read().split("\n") if x])

    part_1 = math.prod([x[0] for x in data.most_common(3)])
    part_2 = math.prod([x[0] for x in data.most_common()[: -3 - 1 : -1]])

    return part_1, part_2


if __name__ == "__main__":
    part_1, part_2 = solve()

    print(f"Part 1: {part_1}")
    print(f"Part 2: {part_2}")

    assert part_1 == 261880080
    assert part_2 == 80366627
