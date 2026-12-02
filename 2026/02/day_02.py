"""
AOC 2026
--- Day 2: Fulminating Farmland ---
"""

from itertools import permutations


def gen_distrance_array(waypoints):

    distance = {}

    for w1, w2 in permutations(waypoints, 2):
        d = (waypoints.index(w2) - waypoints.index(w1)) % len(waypoints)

        if w1 not in distance:
            distance[w1] = {}
        distance[w1][w2] = d
        distance[w1][d] = w2

    for w in waypoints:
        distance[w][w] = 6
        distance[w][6] = w

    return distance


def solve() -> tuple[int, int]:
    waypoints = ["r", "o", "y", "g", "b", "v"]

    with open("input.txt", encoding="utf-8") as fp:
        program = list(fp.readline().strip())

    distance_array = gen_distrance_array(waypoints)

    # Part 1
    part_1 = 0
    cur = "r"
    for x in program:
        part_1 += distance_array[cur][x]
        cur = x

    # Part 2
    part_2 = 0
    cur = "r"
    while len(program) > 0:
        for x in list(range(6, 0, -1)):
            t = distance_array[cur][x]

            try:
                program.remove(t)
                cur = t
                part_2 += x
                break
            except ValueError:
                continue

    return part_1, part_2


if __name__ == "__main__":
    part_1, part_2 = solve()

    print(f"Part 1: {part_1}")
    print(f"Part 2: {part_2}")

    assert part_1 == 3577
    assert part_2 == 5947
