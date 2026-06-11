import Inputs.input as getInput
from Modules.convert_str_array_to_int import *

def process_arounda(data, im, jm, j1, j2, i):
    for i in range(i-1, i+2):
        for j in range(j1-1, j2+2):
            if i >= 0 and i < im and j >= 0 and j < jm:
                if data[i][j] != '.' and not data[i][j].isdigit():
                    return True
    return False

def process_aroundb(data, im, jm, j1, j2, i):

    pos = []
    for i in range(i-1, i+2):
        for j in range(j1-1, j2+2):
            if i >= 0 and i < im and j >= 0 and j < jm:
                if data[i][j] == "*":
                    pos.append((i, j))
    return pos


data = getInput.colonneBasique()
im = len(data)
jm = len(data[0])


def solve_a():
    c = 0
    for i in range(im):
        line = data[i]
        buffer = ""
        start = -1
        for j in range(jm):
            char = line[j]
            if char.isdigit():
                buffer += char
                if start == -1:
                    start = j
            else:
                if buffer:
                    if process_arounda(data, im, jm, start, j-1, i):
                        c += int(buffer)
                    buffer = ""
                    start = -1
        if buffer:
            if process_arounda(data, im, jm, start, j-1, i):
                c += int(buffer)

    return c


def solve_b():
    c = 0
    buffer = ""
    indexes = []
    adj = {}
    for i in range(im):
        for j in range(jm):
            if data[i][j].isdigit() :
                buffer += data[i][j]
                indexes.append(j)
            else:
                if buffer:
                    buffer = int(buffer)
                    pos = process_aroundb(data, im, jm, indexes[0], indexes[-1], i)
                    for p in pos:
                        if p in adj:
                            adj[p]["produit"] *= buffer
                            adj[p]["c"] += 1
                        else:
                            adj[p] = {"c": 1, "produit": buffer}
                    buffer = ""
                    indexes = []
        if buffer:
            buffer = int(buffer)
            pos = process_aroundb(data, im, jm, indexes[0], indexes[-1], i)
            for p in pos:
                if p in adj:
                    adj[p]["produit"] *= buffer
                    adj[p]["c"] += 1
                else:
                    adj[p] = {"c": 1, "produit": buffer}
            buffer = ""
            indexes = []

    for k, v in adj.items():
        if v["c"] > 1:
            c += v["produit"]
    return c



print("=-=-=-=-= AoC 2023 Day 3 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())