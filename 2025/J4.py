import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.tableauDoubleEntree()
    h = len(data)
    w = len(data[0])
    s = 0
    indices = [(0, 1), (1, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (1, -1), (-1, 1)]
    for i in range(h):
        for j in range(w):
            val = data[i][j]
            if val != '@':
                continue
            visible = 0
            # Up
            for di, dj in indices:
                ni, nj = i + di, j + dj
                if 0 <= ni < h and 0 <= nj < w:
                    nval = data[ni][nj]
                    if nval == '@':
                        visible += 1
            if visible < 4:
                s += 1
    return s


def solve_b():

    data = getInput.colonneBasique()
    for l in range(len(data)):
        data[l] = list(data[l])
    print(data)
    h = len(data)
    w = len(data[0])
    s = 0
    indices = [(0, 1), (1, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (1, -1), (-1, 1)]
    changed = True
    while changed:
        changed = False
        for i in range(h):
            for j in range(w):
                val = data[i][j]
                if val != '@':
                    continue
                visible = 0
                # Up
                for di, dj in indices:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < h and 0 <= nj < w:
                        nval = data[ni][nj]
                        if nval == '@':
                            visible += 1
                if visible < 4:
                    changed = True
                    data[i][j] = '.'
                    s += 1
    return s


print("=-=-=-=-= AoC 2025 Day 4 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
