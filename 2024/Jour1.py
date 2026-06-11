import Inputs.input as getInput
from Modules.convert_str_array_to_int import *


def solve_a():
    tab1 = []
    tab2 = []
    data = getInput.matriceBasique("   ")
    for e in data:
        tab1.append(int(e[0]))
        tab2.append(int(e[1]))
    tab1.sort()
    tab2.sort()
    c = sum(abs(tab1[i] - tab2[i]) for i in range(len(tab1)))
    return c

def solve_b():
    tab1 = []
    tab2 = []
    data = getInput.matriceBasique("   ")
    for e in data:
        tab1.append(int(e[0]))
        tab2.append(int(e[1]))
    c = sum(tab1[i] * tab2.count(tab1[i]) for i in range(len(tab1)))
    return c

print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())