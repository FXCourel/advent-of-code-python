import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.colonneBasique()
    cost = 0

    for l in data:
        interval = 1
        while True:
            ligne = list(l)
            good = True
            for i in range(len(ligne)):
                if ligne[i] != '?':
                    # try to put this char backwards every i slots
                    for j in range(i % interval, i, interval):
                        if ligne[j] in [ligne[i], '?']:
                            ligne[j] = ligne[i]
                        else:
                            good = False
                            break
            if good:
                break
            interval+= 1
        cost += interval
    return cost


def solve_b():

    data = getInput.colonneBasique()
    cost = 0

    l = ""
    for c in data:
        l += c

    interval = 1
    while True:
        ligne = list(l)
        good = True
        for i in range(len(ligne)):
            if ligne[i] != '?':
                # try to put this char backwards every i slots
                for j in range(i % interval, i, interval):
                    if ligne[j] in [ligne[i], '?']:
                        ligne[j] = ligne[i]
                    else:
                        good = False
                        break
        if good:
            break
        interval+= 1
    return interval


print("=-=-=-=-= AoC 2026 Day 4 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
