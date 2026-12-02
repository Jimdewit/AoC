import re
from typing import Tuple


def get_input() -> Tuple[dict[int, list[str]], list[str]]:
    packages = {}
    tree_surfaces = []
    current_package = []
    x = 0
    with open('./test_input.txt', 'r') as input_file:
        lines = [l.strip('\n') for l in input_file.readlines()]
    for l in lines:
        if re.match(r'\d+x\d.*', l):
            tree_surfaces.append(l.split(':'))
        elif re.match(r'\d+:^', l):
            packages[x] = current_package
            current_package = []
            if int(l.split(':')[0]) > 0:
                x += 1
        elif l == '\n':
            packages[x] = current_package
        else:
            current_package.append([l])


    return packages, tree_surfaces


def solve():
    packages, tree_surfaces = get_input()
    print(packages)
    print(tree_surfaces)


if __name__ == "__main__":
    solve()
