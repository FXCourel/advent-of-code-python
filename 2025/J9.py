import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import itertools


def solve_a():

    data = getInput.matriceBasique(",")
    convert_str_array_to_int(data)
    area = 0
    for i in range(len(data)):
        for j in range(i+1, len(data)):
            new_area = (abs(data[i][0]-data[j][0])+1) * (abs(data[i][1]-data[j][1])+1)
            if new_area > area:
                area = new_area
    return area


def solve_b():

    data = getInput.matriceBasique(",")
    convert_str_array_to_int(data)
    area = 0
    p = None
    for i in range(len(data)):
        for j in range(i+1, len(data)):
            # Check if the rectangle is valid
            new_area = (abs(data[i][0]-data[j][0])+1) * (abs(data[i][1]-data[j][1])+1)
            if new_area > area:
                valid = True
                # print(new_area, area, data[i], data[j])
                for k in range(len(data)):
                    nexti = (k + 1) % len(data)
                    if not (data[k][1] >= max(data[i][1], data[j][1]) and data[nexti][1] >= max(data[i][1], data[j][1])
                            or (data[k][1] <= min(data[i][1], data[j][1]) and data[nexti][1] <= min(data[i][1], data[j][1]))
                            or (data[k][0] >= max(data[i][0], data[j][0]) and data[nexti][0] >= max(data[i][0], data[j][0]))
                            or (data[k][0] <= min(data[i][0], data[j][0]) and data[nexti][0] <= min(data[i][0], data[j][0]))):
                        valid = False
                        break
                if valid:
                    area = new_area
                    p = (data[i], data[j])
    return area, p


print("=-=-=-=-= AoC 2025 Day X =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
