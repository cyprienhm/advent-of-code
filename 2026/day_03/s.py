import enum
from pathlib import Path


def part1(data: list[str]):
    pts = []
    for i, row in enumerate(data):
        for j, elt in enumerate(row):
            if elt == "#":
                pts.append((i, j))

    tot = 0
    found = []
    for first in range(len(pts)):
        for second in range(first + 1, len(pts)):
            i1, j1 = pts[first]
            i2, j2 = pts[second]

            if i1 == i2 or j1 == j2:
                side = abs(i1 - i2) + abs(j2 - j1)
                around = [
                    (i1 + i * side, j1 + j * side)
                    for (i, j) in [
                        (1, 0),
                        (0, 1),
                        (0, 0),
                        (1, 1),
                    ]
                ]
                in_grid = tuple(sorted([c for c in around if c in pts]))
                if len(in_grid) == 4 and in_grid not in found:
                    tot += 1
                    found.append(in_grid)
    return tot


def part2(data: list[str]):
    pts = []
    for i, row in enumerate(data):
        for j, elt in enumerate(row):
            if elt == "#":
                pts.append((i, j))

    tot = 0
    found = []
    for first in range(len(pts)):
        print(first, len(pts))
        for second in range(first + 1, len(pts)):
            i1, j1 = pts[first]
            i2, j2 = pts[second]

            up_down = i2 - i1
            left_right = j2 - j1

            around = (
                (i1, j1),
                (i1 + up_down, j1 + left_right),
                (i1 + up_down + left_right, j1 + left_right - up_down),
                (i1 + left_right, j1 - up_down),
            )

            in_grid = sorted([c for c in around if c in pts])

            if len(in_grid) == 4 and in_grid not in found:
                tot += 1
                found.append(in_grid)
    print(found)
    return tot


for fname in ["example.txt", "input.txt"][:]:
    to_read = Path(__file__).parent / fname
    print(f"running with {to_read.name}")
    data = open(to_read).read().strip().split("\n")
    print(part1(data))
    print(part2(data))
