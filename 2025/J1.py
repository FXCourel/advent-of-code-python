import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    lines = getInput.colonneBasique()
    count = 50
    zeroes = 0
    for l in lines:
        c = l[0]
        number = int(l[1:])
        if c == 'R':
            count += number
        else:
            count -= number
        count %= 100
        if count == 0:
            zeroes += 1
    return zeroes

def solve_b():

    lines = getInput.colonneBasique()
    count = 50
    zeroes = 0
    for l in lines:
        c = l[0]
        number = int(l[1:])
        prev_count = count
        if c == 'R':
            count += number
        else:
            count -= number
        zeroes += abs(count // 100) - (1 if prev_count == 0 and count < 0 else 0) + (1 if count % 100 == 0 and prev_count > 0 and prev_count > count else 0)

        count %= 100
    return zeroes


print("=-=-=-=-= AoC 2025 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
