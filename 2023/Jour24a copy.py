from typing import Any
import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from collections import deque
from queue import PriorityQueue
from Modules.map import *
from itertools import combinations
import numpy as np

data = getInput.matriceDoubleSplit('@ ', ', ')
convert_str_array_to_int(data)
print(data)

EPSILON = 0.0000001

def line_intersection(line1, line2):

    xdiff = (line1[0][0] - line1[1][0], line2[0][0] - line2[1][0])
    ydiff = (line1[0][1] - line1[1][1], line2[0][1] - line2[1][1])

    def det(a, b):
        return a[0] * b[1] - a[1] * b[0]

    div = det(xdiff, ydiff)
    if div == 0:
        return None, None

    d = (det(*line1), det(*line2))
    x = det(d, xdiff) / div
    y = det(d, ydiff) / div
    return x, y



equations = []
for line in data:
    ax = line[1][0]
    bx = line[0][0]
    ay = line[1][1]
    by = line[0][1]
    equations.append(((bx, by), (ax, ay)))
print(equations)

LOWER = 200000000000000
UPPER = 400000000000000

def solve_a():
    sol = 0
    for e1, e2 in combinations(equations, 2):
        p1, v1 = e1
        p2, v2 = e2
        p1_after = (p1[0] + v1[0], p1[1] + v1[1])
        p2_after = (p2[0] + v2[0], p2[1] + v2[1])
        x, y = line_intersection((p1, p1_after), (p2, p2_after))
        print(x, y)
        if x is None:
            continue
        dx = x - p1[0]
        dy = y - p1[1]
        if (dx > 0) == (v1[0] > 0) and (dy > 0) == (v1[1] > 0):
            print("ok")
        else:
            continue
        dx = x - p2[0]
        dy = y - p2[1]
        if (dx > 0) == (v2[0] > 0) and (dy > 0) == (v2[1] > 0):
            pass
        else:
            continue
        if LOWER <= x <= UPPER and LOWER <= y <= UPPER:
            sol += 1
    return sol
        
    
print(solve_a())