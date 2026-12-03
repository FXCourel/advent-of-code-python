import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
from itertools import combinations

def solve_a():

    data = getInput.tableauDoubleEntree()
    c = 0
    for x in range(len(data[0]) - 1):
        for y in range(len(data) - 1):
            if data[y][x] == '#':
                for x2 in range(x + 1, len(data[0])):
                    if data[y][x2] == '#':
                        l = x2 - x
                        y2 = y + l
                        if y2 < len(data) and data[y2][x2] == '#' and data[y2][x] == '#':
                            c += 1

    return c


def solve_b():

    data = getInput.tableauDoubleEntree()
    c = 0
    trees = [(y,x) for y in range(len(data)) for x in range(len(data[0])) if data[y][x] == '#']
    seen = []
    for p in list(combinations(trees, 2)):
        c1, c2 = p
        y1, x1 = c1
        y2, x2 = c2
        dx = x2 - x1
        dy = y2 - y1
        if dx < 0 or dy < 0 or (dx == 0 and dy == 0):
            continue
        x3 = x2 - dy
        y3 = y2 + dx
        x4 = x1 - dy
        y4 = y1 + dx
        if 0 <= y3 < len(data) and 0 <= x3 < len(data[0]) and data[y3][x3] == '#' and 0 <= y4 < len(data) and 0 <= x4 < len(data[0]) and data[y4][x4] == '#':
            s = set([(y1, x1), (y2, x2), (y3, x3), (y4, x4)])
            if s in seen:
                continue
            seen.append(s)
            c += 1

    return c


print("=-=-=-=-= AoC 2026 Day 3 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
