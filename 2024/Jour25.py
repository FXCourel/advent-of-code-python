from itertools import product
import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

class Lock:
    
    def __init__(self, matrix):
        self.heights = []
        for col in range(len(matrix[0])):
            h = 0
            for row in range(len(matrix)):
                if matrix[row][col] == "#":
                    h += 1
                else:
                    break
            self.heights.append(h)
            
    def __repr__(self):
        return f"Lock({self.heights})"
            
class Key:
    
    def __init__(self, matrix):
        self.heights = []
        for col in range(len(matrix[0])):
            h = 0
            for row in range(len(matrix) - 1, -1, -1):
                if matrix[row][col] == "#":
                    h += 1
                else:
                    break
            self.heights.append(h)

    def __repr__(self):
        return f"Key({self.heights})"
    
    def match(self, lock: Lock):
        return all(self.heights[i] + lock.heights[i] <= 5 for i in range(len(self.heights)))


def parse(grid):
    if grid[0][0] == "#":
        return Lock(grid[1:-1])
    else:
        return Key(grid[1:-1])

def solve_a():

    data = getInput.colonneSeparesEspaces()
    locks = []
    keys = []
    for grid in data:
        obj = parse(grid)
        if isinstance(obj, Lock):
            locks.append(obj)
        else:
            keys.append(obj)
    # print(locks)
    # print(keys)
    
    count = 0
    
    for lock, key in product(locks, keys):
        if key.match(lock):
            count += 1
            
    return count



print("=-=-=-=-= AoC 2024 Day 25 =-=-=-=-=")
print("Part 1:", solve_a())
