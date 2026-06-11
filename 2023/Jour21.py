import Inputs.input as getInput
from collections import deque
from Modules.map import printMatrice
import numpy as np

data = getInput.tableauDoubleEntree()


def interpolation_lagrange(x0, y0, x1, y1, x2, y2):
    # Retourne le polynome
    # pour les points (x0, y0), (x1, y1), (x2, y2)
    a0_x = lambda x: y0 * ((x - x1) * (x - x2)) / ((x0 - x1) * (x0 - x2))
    a1_x = lambda x: y1 * ((x - x0) * (x - x2)) / ((x1 - x0) * (x1 - x2))
    a2_x = lambda x: y2 * ((x - x0) * (x - x1)) / ((x2 - x0) * (x2 - x1))

    return lambda x: a0_x(x) + a1_x(x) + a2_x(x)

class Graph():

    def __init__(self):
        self.adjency = {}

    def add_edge(self, node1, node2):
        if node1 not in self.adjency:
            self.adjency[node1] = []
        self.adjency[node1].append(node2)

    def exists_edge(self, node1, node2):
        if node1 not in self.adjency:
            return False
        return node2 in self.adjency[node1]

    def find_range(self, steps, start):
        current = set([start])
        next = set()
        visited = set()
        for _ in range(steps):
            for node in current:
                for neighbour in self.adjency[node]:
                    if neighbour in visited:
                        continue
                    next.add(neighbour)
            current = next
            next = set()
        return len(current)

START = 'S'
VALID = ['.', 'S']
WIDTH = len(data)

g = Graph()
for y in range(WIDTH):
    for x in range(WIDTH):
        if data[y][x] in VALID:
            if data[y][x] == 'S':
                START = (x,y)
            if y > 0 and data[y-1][x] in VALID:
                g.add_edge((x,y), (x,y-1))
            if x > 0 and data[y][x-1] in VALID:
                g.add_edge((x,y), (x-1,y))
            if y < WIDTH-1 and data[y+1][x] in VALID:
                g.add_edge((x,y), (x,y+1))
            if x < WIDTH-1 and data[y][x+1] in VALID:
                g.add_edge((x,y), (x+1,y))


def solve_a():
    return g.find_range(64, START)


def solve_b():
    a0 = g.find_range(65, START)
    a1 = g.find_range(65 + 131, START)
    a2 = g.find_range(65 + 2 * 131, START)
    return int(interpolation_lagrange(65, a0, 65 + 131, a1, 65 + 2 * 131, a2)(26501365))



print("=-=-=-=-= AoC 2023 Day 21 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())