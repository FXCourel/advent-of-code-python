import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
from math import lcm
from collections import deque

DIRECTIONS = {
    '>': (1, 0),
    '<': (-1, 0),
    '^': (0, -1),
    'v': (0, 1)
}

NEIGHBOURS = [(1, 0), (-1, 0), (0, 1), (0, -1), (0, 0)]


def compute_all_blizzards():

    map = getInput.tableauDoubleEntree()
    WIDTH = len(map[0])
    HEIGHT = len(map)
    pattern_len = lcm(WIDTH - 2, HEIGHT - 2)
    blizzards_map = [set() for _ in range(pattern_len + 1)]
    for y in range(1, HEIGHT - 1):
        for x in range(1, WIDTH - 1):
            if map[y][x] in DIRECTIONS:
                x_cur, y_cur = x, y
                dx, dy = DIRECTIONS[map[y][x]]
                for i in range(pattern_len + 1):
                    blizzards_map[i].add((x_cur, y_cur))
                    x_cur += dx
                    y_cur += dy
                    if x_cur == 0:
                        x_cur = WIDTH - 2
                    elif x_cur == WIDTH - 1:
                        x_cur = 1
                    if y_cur == 0:
                        y_cur = HEIGHT - 2
                    elif y_cur == HEIGHT - 1:
                        y_cur = 1
    assert blizzards_map[0] == blizzards_map[pattern_len]
    blizzards_map.pop()
    print("Blizzards map computed")
    return blizzards_map, pattern_len, (WIDTH, HEIGHT)

def solve_a():

    time_to_blizzards, pattern_len, (WIDTH, HEIGHT) = compute_all_blizzards()

    # for (i, map) in enumerate(time_to_blizzards):
    #     print(i, map)

    visited = set()
    queue = deque([(1, 0, 0)])
    end = (WIDTH - 2, HEIGHT - 1)

    def get_neighbours(x, y, time, blizzards):

        def is_in_grid(tx, ty):
            return (0 < tx < WIDTH - 1 and 0 < ty < HEIGHT - 1) or (tx, ty) in ((1, 0), end)

        return [
            (x + dx, y + dy, time + 1)
            for dx, dy in NEIGHBOURS
            if (x + dx, y + dy) not in blizzards and is_in_grid(x + dx, y + dy)
        ]

    while queue:
        x, y, time = queue.popleft()
        time_mod = time % pattern_len
        next_time_mod = (time + 1) % pattern_len
        if (x, y, time_mod) in visited:
            continue
        # print(x, y, time)
        visited.add((x, y, time_mod))
        if (x, y) == end:
            return time
        next_blizzards = time_to_blizzards[next_time_mod]
        for neighbour in get_neighbours(x, y, time, next_blizzards):
            queue.append(neighbour)

def solve_b():

    time_to_blizzards, pattern_len, (WIDTH, HEIGHT) = compute_all_blizzards()

    # for (i, map) in enumerate(time_to_blizzards):
    #     print(i, map)

    visited = set()
    start = (1, 0)
    end = (WIDTH - 2, HEIGHT - 1)
    queue = deque([(1, 0, 0, end, False, False)])

    def get_neighbours(x, y, time, obj, stop_on_end, passed_by_start, blizzards):

        def is_in_grid(tx, ty):
            return (0 < tx < WIDTH - 1 and 0 < ty < HEIGHT - 1) or (tx, ty) in ((1, 0), end)
        
        new_obj = obj
        if (x, y) == end and not stop_on_end:
            new_obj = start
        elif (x, y) == start and stop_on_end:
            new_obj = end

        return [
            (x + dx, y + dy, time + 1, new_obj, stop_on_end or (x, y) == end, passed_by_start or ((x, y) == start and stop_on_end))
            for dx, dy in NEIGHBOURS
            if (x + dx, y + dy) not in blizzards and is_in_grid(x + dx, y + dy)
        ]

    while queue:
        node = queue.popleft()
        x, y, time, obj, stop_on_end, passed_by_start = node
        time_mod = time % pattern_len
        next_time_mod = (time + 1) % pattern_len
        if node in visited:
            continue
        print(node)
        visited.add(node)
        if (x, y) == end and passed_by_start:
            return time
        next_blizzards = time_to_blizzards[next_time_mod]
        for neighbour in get_neighbours(x, y, time, obj, stop_on_end, passed_by_start, next_blizzards):
            queue.append(neighbour)


print("=-=-=-=-= AoC 2022 Day 24 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
