import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import re


def solve_a():

    data = getInput.colonneSeparesEspaces()
    sizes = []
    for gift in data[:-1]:
        gift.pop(0)
        sizes.append(sum(g.count("#") for g in gift))
    # print(data, sizes)
    requests = data[-1]
    regex = re.compile(r"(\d+)x(\d+): (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)")
    possible = 0
    for r in requests:
        match = regex.match(r)
        if match:
            l = list(map(int, match.groups()))
            width = l.pop(0)
            height = l.pop(0)
            size = width * height
            size_to_fit = sum(l[i] * sizes[i] for i in range(len(sizes)))
            if size_to_fit <= size:
                possible += 1
                continue
    return possible


print("=-=-=-=-= AoC 2025 Day 12 =-=-=-=-=")
print("Part 1:", solve_a())
