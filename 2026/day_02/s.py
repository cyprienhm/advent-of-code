from collections import Counter
from pathlib import Path

example = Path(__file__).parent / "example.txt"
true_input = Path(__file__).parent / "input.txt"
to_read = true_input

print(f"running with {to_read.name}")
data = open(to_read).read().strip()


def part1(data: list[str]):
    ckpts = "roygbv"
    total = 0
    data = "r" + data
    print(data)
    for i in range(1, len(data)):
        total += ((ckpts.index(data[i]) - ckpts.index(data[i - 1])) % 6) or 6
    return total


ckpts = "roygbv"


def dist(a, b):
    return ((ckpts.index(b) - ckpts.index(a)) % len(ckpts)) or len(ckpts)


dist_directions = {a: {b: dist(a, b) for b in ckpts} for a in ckpts}


def part2(data: str):
    total = 0
    data = Counter(data)
    loc = "r"
    while sum(data.values()) > 0:
        next_loc = max(data, key=dist_directions[loc].get)
        total += (data[next_loc] - 1) * len(ckpts) + dist_directions[loc][
            next_loc
        ]
        data.pop(next_loc)
        loc = next_loc
    return total


print(part1(data))
print(part2(data))
