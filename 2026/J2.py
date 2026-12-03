import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.ligneUnique('')[1:-1]
    colors = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5 ,
    }
    dist = 0
    pos = 0 #red

    for c in data:
        val = colors[c]
        if val > pos:
            dist += val - pos
        elif val <= pos:
            dist += 6 - (pos - val)
        pos = val
    return dist


def solve_b():

    data = getInput.ligneUnique('')[1:-1]
    colors = {
        'r': 6,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5 ,
    }

    for i in range(len(data)):
        data[i] = colors[data[i]]

    dist = 0
    pos = 0

    data.sort(reverse=True)
    for i in range(len(data)):
        if data[i] == 6:
            data[i] = 0

    for val in data:
        if val > pos:
            dist += val - pos
        elif val <= pos:
            dist += 6 - (pos - val)
        pos = val
    return dist


print("=-=-=-=-= AoC 2026 Day 2 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
