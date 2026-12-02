from functools import reduce
from pathlib import Path

example = Path(__file__).parent / "example.txt"
true_input = Path(__file__).parent / "input.txt"
to_read = true_input

print(f"running with {to_read.name}")
data = open(to_read).read().strip().split("\n")


def part1(data: list[str]):
    nums = [int(c) for c in data]
    counts = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    top = sorted(counts, key=counts.get, reverse=True)[:3]
    return reduce(lambda x, y: x * y, top, 1)


def part2(data: list[str]):
    nums = [int(c) for c in data]
    counts = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    top = sorted(counts, key=counts.get, reverse=False)[:3]
    return reduce(lambda x, y: x * y, top, 1)


print(part1(data))
print(part2(data))
