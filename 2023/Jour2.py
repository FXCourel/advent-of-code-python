import Inputs.input as getInput
from Modules.convert_str_array_to_int import *

# REGEX Input
# 'Game.*: ' >> ''
data = getInput.matriceDoubleSplit("; ",", ")
RED = 12
GREEN = 13
BLUE = 14


def solve_a():
    c=0
    numbers = {"red":12, "green":13, "blue":14}
    for i, game in enumerate(data):
        ok = True
        for set in game:
            for boule in set:
                n, color = boule.split(" ")
                if color in numbers.keys() and numbers[color] < int(n):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            c += i+1
    return c


def solve_b():
    c=0
    for i, game in enumerate(data):
        numbers = {"red":0, "green":0, "blue":0}
        for set in game:
            for boule in set:
                n, color = boule.split(" ")
                if color in numbers.keys():
                    numbers[color] = max(numbers[color], int(n))
        c += numbers["red"] * numbers["green"] * numbers["blue"]

    return c



print("=-=-=-=-= AoC 2023 Day 2 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())