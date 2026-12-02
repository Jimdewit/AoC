from collections import Counter

DISTANCES = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}


def find_distance(cur: int, nxt: int) -> int:
    if cur < nxt:
        return nxt - cur
    if cur > nxt:
        return 6 - cur + nxt
    return 6


def part_one(inp):
    dst = 0
    dst += DISTANCES[inp[0]] - 1 if DISTANCES[inp[0]] != 1 else 6
    for pos in range(len(inp)-1):
        cur = DISTANCES[inp[pos]]
        nxt = DISTANCES[inp[pos + 1]]
        dst += find_distance(cur, nxt)
    print(f"Total distance = {dst}")


def part_two(inp):
    dst = 1
    start = inp[0]
    cnt = Counter(inp)
    length = len(cnt.keys())
    dst *= 6 * cnt[start]
    cnt.pop(start)
    cur = start
    for _ in range(length-1):
        tmp_dst = 0
        for tmp_nxt in cnt.keys():
            if find_distance(DISTANCES[cur], DISTANCES[tmp_nxt]) > tmp_dst:
                tmp_dst = find_distance(DISTANCES[cur], DISTANCES[tmp_nxt])
                nxt = tmp_nxt
        dst += (tmp_dst + 6 * (cnt[nxt]-1))
        cur = nxt
        cnt.pop(cur)
    print(f"Total distance = {dst}")


def get_input():
    with open('./input.txt', 'r') as input_file:
        line = input_file.read().strip('\n')
    return line


def solve():
    daily_input = get_input()
    part_one(daily_input)
    part_two(daily_input)


if __name__ == "__main__":
    solve()
