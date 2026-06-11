import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
from collections import defaultdict

N, S, E, W = (0, -1), (0, 1), (1, 0), (-1, 0)

DIRECTIONS = {
    N: [(-1, -1), (0, -1), (1, -1)],
    S: [(-1, 1), (0, 1), (1, 1)],
    E: [(1, -1), (1, 0), (1, 1)],
    W: [(-1, -1), (-1, 0), (-1, 1)]
}

ALL_DIRECTIONS = [(-1, -1), (0, -1), (1, -1),
                  (-1, 0), (1, 0),
                  (-1, 1), (0, 1), (1, 1)]


class Elf:
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.proposed_move = None
        
    def calc_proposed_move(self, grid_to_elves, directions_order):
        # Need to move ?
        if all((self.x + dx, self.y + dy) not in grid_to_elves for dx, dy in ALL_DIRECTIONS):
            self.proposed_move = None
            return None
        for direction in directions_order:
            if all((self.x + dx, self.y + dy) not in grid_to_elves for dx, dy in DIRECTIONS[direction]):
                self.proposed_move = (self.x + direction[0], self.y + direction[1])
                return self.proposed_move
        self.proposed_move = None
        return None
    
    def move(self, wanted_moves, grid_to_elves: set):
        if self.proposed_move and wanted_moves[self.proposed_move] == 1:
            grid_to_elves.remove((self.x, self.y))
            grid_to_elves.add(self.proposed_move)
            self.x, self.y = self.proposed_move
            return True
        return False

def print_grid(grid_to_elves):
    min_x = min(x for x, _ in grid_to_elves)
    max_x = max(x for x, _ in grid_to_elves)
    min_y = min(y for _, y in grid_to_elves)
    max_y = max(y for _, y in grid_to_elves)
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            if (x, y) in grid_to_elves:
                print("#", end="")
            else:
                print(".", end="")
        print()
    print()

def solve(n_rounds):
    
    grid = getInput.tableauDoubleEntree()
    elves: list[Elf] = []
    grid_to_elves = set()
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "#":
                elf = Elf(x, y)
                elves.append(elf)
                grid_to_elves.add((x, y))
                
    directions_order = [N, S, W, E]
    for i in range(n_rounds):
        wanted_moves = defaultdict(int)
        for elf in elves:
            wanted_moves[elf.calc_proposed_move(grid_to_elves, directions_order)] += 1
        for elf in elves:
            elf.move(wanted_moves, grid_to_elves)
        # print(i + 1, directions_order)
        # print_grid(grid_to_elves)
        directions_order.append(directions_order.pop(0))
    min_x = min(x for x, _ in grid_to_elves)
    max_x = max(x for x, _ in grid_to_elves)
    min_y = min(y for _, y in grid_to_elves)
    max_y = max(y for _, y in grid_to_elves)
    rectangle_size = (max_x - min_x + 1) * (max_y - min_y + 1)
    
    return rectangle_size - len(elves)



def solve_a():

    grid = getInput.tableauDoubleEntree()
    elves: list[Elf] = []
    grid_to_elves = set()
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "#":
                elf = Elf(x, y)
                elves.append(elf)
                grid_to_elves.add((x, y))
                
    directions_order = [N, S, W, E]
    for _ in range(10):
        wanted_moves = defaultdict(int)
        for elf in elves:
            wanted_moves[elf.calc_proposed_move(grid_to_elves, directions_order)] += 1
        for elf in elves:
            elf.move(wanted_moves, grid_to_elves)
        directions_order.append(directions_order.pop(0))
    min_x = min(x for x, _ in grid_to_elves)
    max_x = max(x for x, _ in grid_to_elves)
    min_y = min(y for _, y in grid_to_elves)
    max_y = max(y for _, y in grid_to_elves)
    rectangle_size = (max_x - min_x + 1) * (max_y - min_y + 1)
    
    return rectangle_size - len(elves)

def solve_b():

    grid = getInput.tableauDoubleEntree()
    elves: list[Elf] = []
    grid_to_elves = set()
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "#":
                elf = Elf(x, y)
                elves.append(elf)
                grid_to_elves.add((x, y))
                
    directions_order = [N, S, W, E]
    continue_round = True
    i = 0
    while continue_round:
        i += 1
        continue_round = False
        wanted_moves = defaultdict(int)
        for elf in elves:
            wanted_moves[elf.calc_proposed_move(grid_to_elves, directions_order)] += 1
        for elf in elves:
            if elf.move(wanted_moves, grid_to_elves):
                continue_round = True
        directions_order.append(directions_order.pop(0))
    return i



print("=-=-=-=-= AoC 2022 Day 23 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
