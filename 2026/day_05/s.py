import itertools
import re
from pathlib import Path


def part1(prg: list[str]):
    results = set()
    for one in itertools.product(prg, repeat=3):
        one_result = run_prg(one)
        results.add(one_result)
    return sum(results)


def run_prg(prg, screen=0):
    if len(prg) == 0:
        return screen
    head, tail = prg[0], prg[1:]
    f, ins = parse(head)
    new_screen = name2func[f](screen, *ins)
    return run_prg(tail, new_screen)


def part2(data: list[str]):
    results = set()
    for one in itertools.product(prg, repeat=3):
        one_result = run_prg(one)
        results.add(one_result)
    return sum(results)


def parse(button: str):
    m = re.match(r"\[(\d+)->(\d+)\]", button)
    if m:
        return "replace", tuple(int(c) for c in m.groups())

    m = re.match(r"\[\/(\d+)\]", button)
    if m:
        return "div", tuple(int(c) for c in m.groups())
    m = re.match(r"\[(\d+)\]", button)
    if m:
        return "app", tuple(int(c) for c in m.groups())
    m = re.match(r"\[\*(\d+)\]", button)
    if m:
        return "mult", tuple(int(c) for c in m.groups())
    m = re.match(r"\[oct\]", button)
    if m:
        return "octal", ()
    m = re.match(r"\[bksp\]", button)
    if m:
        return "bksp", ()


def replace(cur, fro, to):
    return int(str(cur).replace(str(fro), str(to)))


def div(cur, by):
    return cur // by


def app(cur, num):
    return int(str(cur) + str(num))


def mult(cur, num):
    return cur * num


def octal(cur):
    return int(oct(cur)[2:])


def bksp(cur):
    s = str(cur)[:-1]
    if len(s) == 0:
        return 0
    return int(s)


def app(cur, by):
    return int(str(cur) + str(by))


name2func = {
    "app": app,
    "replace": replace,
    "div": div,
    "app": app,
    "mult": mult,
    "octal": octal,
    "bksp": bksp,
}


for fname in ["example.txt", "input.txt"]:
    to_read = Path(__file__).parent / fname
    print(f"running with {to_read.name}")
    data = open(to_read).read().strip()
    prg = data.split(" ")
    print(part1(prg))
    print(part2(prg))
