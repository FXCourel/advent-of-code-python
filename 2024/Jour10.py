import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


class Node():
    
    def __init__(self, value):
        self.value = value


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


def solve_a():

    map = getInput.tableauDoubleEntree()
    convert_str_array_to_int(map)
    
    width = len(map[0])
    height = len(map)
    
    def find_hiking_path(x, y):
        stack = [(x, y)]
        deja_vu = set()
        count = 0
        while stack:
            x, y = stack.pop()
            if (x, y) in deja_vu:
                continue
            deja_vu.add((x, y))
            if map[y][x] == 9:
                count += 1
                continue
            for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                nx, ny = x + dx, y + dy
                if nx < 0 or nx >= width or ny < 0 or ny >= height:
                    continue
                elif map[ny][nx] == map[y][x] + 1:
                    stack.append((nx, ny))
        return count
        
    count = 0
    
    for y in range(height):
        for x in range(width):
            if map[y][x] == 0:
                count += find_hiking_path(x, y)
    
    return count

def solve_b():

    map = getInput.tableauDoubleEntree()
    convert_str_array_to_int(map)
    
    width = len(map[0])
    height = len(map)
    
    def find_hiking_path(x, y):
        stack = [(x, y)]
        count = 0
        while stack:
            x, y = stack.pop()
            if map[y][x] == 9:
                count += 1
                continue
            for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                nx, ny = x + dx, y + dy
                if nx < 0 or nx >= width or ny < 0 or ny >= height:
                    continue
                elif map[ny][nx] == map[y][x] + 1:
                    stack.append((nx, ny))
        return count
        
    count = 0
    
    for y in range(height):
        for x in range(width):
            if map[y][x] == 0:
                count += find_hiking_path(x, y)
    
    return count

print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
