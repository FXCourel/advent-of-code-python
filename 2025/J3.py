import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.colonneBasique()
    s = 0
    for line in data:
        print(line)
        s += max(int(line[i] + line[j]) for i in range(len(line)) for j in range(i + 1, len(line)))
    return s


def solve_b():

    data = getInput.colonneBasique()
    s = 0
    for line in data:
        l = [int(line[x]) for x in range(len(line))]
        first_index = -1
        number_t = ""
        for x in range(12-1, -1, -1):
            # Find all argmax
            number = max(l[first_index+1:-x]) if x != 0 else max(l[first_index+1:])
            print(number, first_index, x)
            first_index = l[first_index+1:].index(number) + first_index + 1
            number_t += str(number)
        print(number_t)
        s += int(number_t)
    return s


print("=-=-=-=-= AoC 2025 Day 3 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
