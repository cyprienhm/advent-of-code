from pathlib import Path


def part1(data: list[str]):
    pass


def part2(data: list[str]):
    pass


for fname in ["example.txt", "input.txt"]:
    to_read = Path(__file__).parent / fname
    print(f"running with {to_read.name}")
    data = open(to_read).read().strip().split("\n")
    print(part1(data))
    print(part2(data))
