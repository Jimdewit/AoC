import math
from collections import Counter


def part_one(inp: list[int]):
    top_three = [k for k, _ in Counter(inp).most_common()[:3]]
    print(math.prod(top_three))


def part_two(inp: list[int]):
    bottom_three = [k for k, _ in Counter(inp).most_common()[-3:]]
    print(math.prod(bottom_three))


def get_inp():
    with open('./inp.txt', 'r') as inp_file:
        lines = [int(l.strip('\n')) for l in inp_file.readlines()]
    return lines


def solve():
    daily_inp = get_inp()
    part_one(daily_inp)
    part_two(daily_inp)


if __name__ == "__main__":
    solve()
