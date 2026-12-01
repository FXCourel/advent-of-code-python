import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.colonneBasique()
    convert_str_array_to_int(data)
    s = set(data)
    d = dict()
    for i in s:
        d[i] = data.count(i)
    x1 = max(d, key=d.get)
    d[x1] = 0
    x2 = max(d, key=d.get)
    d[x2] = 0
    x3 = max(d, key=d.get)
    d[x3] = 0
    return x1 * x2 * x3


def solve_b():

    data = getInput.colonneBasique()
    convert_str_array_to_int(data)
    s = set(data)
    d = dict()
    for i in s:
        d[i] = data.count(i)
    x1 = min(d, key=d.get)
    d[x1] = 10000000000000000000000
    x2 = min(d, key=d.get)
    d[x2] = 10000000000000000000000
    x3 = min(d, key=d.get)
    d[x3] = 10000000000000000000000
    return x1 * x2 * x3


print("=-=-=-=-= AoC 2026 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
