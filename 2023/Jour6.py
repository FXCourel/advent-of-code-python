import Inputs.input as getInput
from Modules.convert_str_array_to_int import *


def solve(data):
    g=1
    for race in data:
        c=0
        for time in range(race["time"]):
            speed = time
            remaining = race["time"] - time
            distance = speed * remaining
            if distance > race["dist"]:
                c+=1
        g*=c
    return g


def solve_a():

    data = getInput.matriceBasique(" ")
    clean_str_array(data)
    convert_str_array_to_int(data)
    data[0].pop(0)
    data[1].pop(0)
    data = [{"time": data[0][i], "dist": data[1][i]} for i in range(len(data[0]))]

    return solve(data)


def solve_b():

    data = getInput.matriceBasique(" ")
    clean_str_array(data)
    data[0].pop(0)
    data[1].pop(0)

    data = [{"time": int("".join(data[0])), "dist": int("".join(data[1]))}]

    return solve(data)



print("=-=-=-=-= AoC 2023 Day 6 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())