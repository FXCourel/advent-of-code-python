import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from Modules.map import *

# Increase recursion limit
import sys
sys.setrecursionlimit(100000)

data = getInput.matriceBasique(" ")
convert_str_array_to_int(data)


def solve_a():

    area = 0
    outer = 0
    polygon = [(0, 0)]
    min_x = 0
    min_y = 0

    for instr in data:
        if instr[0] == 'U':
            y = polygon[-1][1] + instr[1]
            if y < min_y:
                min_y = y
            polygon.append((polygon[-1][0], y))
        elif instr[0] == 'D':
            y = polygon[-1][1] - instr[1]
            if y < min_y:
                min_y = y
            polygon.append((polygon[-1][0], y))
        elif instr[0] == 'R':
            x = polygon[-1][0] + instr[1]
            if x < min_x:
                min_x = x
            polygon.append((x, polygon[-1][1]))
        elif instr[0] == 'L':
            x = polygon[-1][0] - instr[1]
            if x < min_x:
                min_x = x
            polygon.append((x, polygon[-1][1]))
        outer += instr[1]

    # Reindex to nautral numbers
    polygon = [(p[0] - min_x, p[1] - min_y) for p in polygon]

    for i in range(len(polygon) - 1):
        next = i + 1
        area += polygon[i][0] * polygon[next][1] - polygon[i][1] * polygon[next][0]
    area = abs(area) // 2
    # Pick's theorem
    # https://en.wikipedia.org/wiki/Pick%27s_theorem
    inner = area - outer // 2 + 1
    return outer + inner


def solve_b():

    # Shoelace formula
    area = 0
    outer = 0
    polygon = [(0, 0)]
    min_x = 0
    min_y = 0

    for instr in data:
        instr = instr[2][2:-1]
        instr = [instr[-1], int(instr[0:-1], 16)]
        if instr[0] == '3':
            y = polygon[-1][1] + instr[1]
            if y < min_y:
                min_y = y
            polygon.append((polygon[-1][0], y))
        elif instr[0] == '1':
            y = polygon[-1][1] - instr[1]
            if y < min_y:
                min_y = y
            polygon.append((polygon[-1][0], y))
        elif instr[0] == '0':
            x = polygon[-1][0] + instr[1]
            if x < min_x:
                min_x = x
            polygon.append((x, polygon[-1][1]))
        elif instr[0] == '2':
            x = polygon[-1][0] - instr[1]
            if x < min_x:
                min_x = x
            polygon.append((x, polygon[-1][1]))
        outer += instr[1]

    # Reindex to nautral numbers
    polygon = [(p[0] - min_x, p[1] - min_y) for p in polygon]

    for i in range(len(polygon) - 1):
        next = i + 1
        area += polygon[i][0] * polygon[next][1] - polygon[i][1] * polygon[next][0]
    area = abs(area) // 2

    # Pick's theorem
    # https://en.wikipedia.org/wiki/Pick%27s_theorem
    inner = area - outer // 2 + 1
    return outer + inner



print("=-=-=-=-= AoC 2023 Day 18 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())