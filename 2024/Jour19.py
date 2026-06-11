import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
from collections import deque
from itertools import combinations
from collections import defaultdict


DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def get_neighbours(map, node):

    neighbours = []
    for direction in DIRECTIONS:
        new_node = (node[0] + direction[0], node[1] + direction[1])
        if 0 <= new_node[0] < len(map) and 0 <= new_node[1] < len(map[0]):
            neighbours.append(new_node)
    return neighbours


def all_distances(map):

    nodes = [(x, y) for y in range(len(map)) for x in range(len(map[y])) if map[y][x] != '#']
    distances = {}
    
    def bfs(start):
        visited = set()
        queue = deque([(start, 0)])
        dist = {}
        while queue:
            node, dist = queue.popleft()
            if node in visited:
                continue
            visited.add(node)
            dist[node] = dist
            for neighbour in get_neighbours(map, node):
                if map[neighbour[1]][neighbour[0]] != '#':
                    queue.append((neighbour, dist + 1))
        return dist
        
    return distances

def solve(map, cheat_allowed):
    
    def manhattan(node1, node2):
        return abs(node1[0] - node2[0]) + abs(node1[1] - node2[1])
    
    def bfs(start):
        visited = set()
        queue = deque([(start, 0)])
        dist = {}
        while queue:
            node, d = queue.popleft()
            if node in visited:
                continue
            visited.add(node)
            dist[node] = d
            for neighbour in get_neighbours(map, node):
                if map[neighbour[1]][neighbour[0]] != '#':
                    queue.append((neighbour, d + 1))
        return dist
    
    nodes = [(x, y) for y in range(len(map)) for x in range(len(map[y])) if map[y][x] != '#']
    
    start, end = None, None
    for node in nodes:
        if map[node[1]][node[0]] == 'S':
            start = node
        if map[node[1]][node[0]] == 'E':
            end = node
    assert start is not None and end is not None
    
    cheats = {}
    distances_from_start = bfs(start)
    distances_to_end = bfs(end)
    assert distances_from_start[end] == distances_to_end[start]
    best = distances_from_start[end]
    
    def add_cheat(n):
        if n < 0:
            return
        if n not in cheats:
            cheats[n] = 0
        cheats[n] += 1

    for start_cheat, end_cheat in combinations(nodes, 2):
        if not 0 < (d := manhattan(start_cheat, end_cheat)) <= cheat_allowed:
            continue
        len_path = distances_from_start[start_cheat] + d + distances_to_end[end_cheat]
        len_path_reverse = distances_from_start[end_cheat] + d + distances_to_end[start_cheat]
        add_cheat(best - len_path)
        add_cheat(best - len_path_reverse)
        
    # print(cheats)
        
    return sum(v for k, v in cheats.items() if k >= 100)

def solve_a():

    return solve(getInput.tableauDoubleEntree(), 2)


def solve_b():

    return solve(getInput.tableauDoubleEntree(), 20)

print("=-=-=-=-= AoC 2024 Day 20 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
