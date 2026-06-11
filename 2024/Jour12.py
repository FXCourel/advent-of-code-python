import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def price_region_a(map, x, y, deja_vu):

    area = 0
    fences = 0
    region_id = map[y][x]
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    stack = [(x, y)]
    while stack:
        case = stack.pop()
        x, y = case
        if (x, y) in deja_vu:
            continue
        deja_vu.add((x, y))
        area += 1
        for d in directions:
            x2, y2 = x + d[0], y + d[1]
            if x2 < 0 or x2 >= len(map[0]) or y2 < 0 or y2 >= len(map):
                fences += 1
            elif map[y2][x2] == region_id:
                stack.append((x2, y2))
            else:
                fences += 1

    return area * fences


def price_region_b(map, xs, ys, deja_vu):

    area = 0
    fences = [[0 for _ in range(len(map[0]) * 2 + 2)] for _ in range(len(map) * 2 + 2)]
    region_id = map[ys][xs]
    print(f"Region {region_id}")
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    def add_fence(x, y, direction):
        case = (2*x + 1, 2*y + 1)
        directions = {
            (0, 1): [(1, 1), (0, 1), (-1, 1)],
            (0, -1): [(1, -1), (0, -1), (-1, -1)],
            (1, 0): [(1, 1), (1, 0), (1, -1)],
            (-1, 0): [(-1, 1), (-1, 0), (-1, -1)]
        }
        for d in directions[direction]:
            x_fence, y_fence = case[0] + d[0], case[1] + d[1]
            fences[y_fence][x_fence] = 1

    stack = [(xs, ys)]
    while stack:
        case = stack.pop()
        x, y = case
        if (x, y) in deja_vu:
            continue
        deja_vu.add((x, y))
        area += 1
        for d in directions:
            x2, y2 = x + d[0], y + d[1]
            if x2 < 0 or x2 >= len(map[0]) or y2 < 0 or y2 >= len(map):
                add_fence(x, y, d)
            elif map[y2][x2] == region_id:
                stack.append((x2, y2))
            else:
                add_fence(x, y, d)

    printMatrice(fences)

    def count_sides():
        deja_vu_sides = set()
        
        def start_path(x_start, y_start):
            count = 0
            directions = {
                (0, 1): [(1, 0), (-1, 0)],
                (0, -1): [(1, 0), (-1, 0)],
                (1, 0): [(0, 1), (0, -1)],
                (-1, 0): [(0, 1), (0, -1)]
            }
            d = (1, 0)

            def move(x, y, d):
                return x + d[0], y + d[1]
            
            def opposite(d):
                return -d[0], -d[1]

            x, y = x_start, y_start
            while (x, y) != (x_start, y_start) or count == 0:
                while 0 <= x < width and 0 <= y < height and fences[y][x]:
                    deja_vu_sides.add((x, y))
                    x, y = move(x, y, d)
                x, y = move(x, y, opposite(d))
                count += 1
                for direction in directions[d]:
                    if d == direction:
                        continue
                    x2, y2 = move(x, y, direction)
                    # print(f"Trying {x2}, {y2}")
                    try:
                        if fences[y2][x2]:
                            d = direction
                            break
                    except IndexError:
                        pass
            return count
        
        total = 0
        for i in range(height := len(fences)):
            for j in range(width := len(fences[0])):
                if (i, j) not in deja_vu_sides and fences[i][j] == 1:
                    total += start_path(j, i)

        print(f"Counted {total} sides for region {region_id}")
        return total

    return area * count_sides()


def solve_a():

    map = getInput.tableauDoubleEntree()

    deja_vu = set()
    price = 0

    for y in range(len(map)):
        for x in range(len(map[0])):
            price += price_region_a(map, x, y, deja_vu)

    return price


def solve_b():

    map = getInput.tableauDoubleEntree()

    deja_vu = set()
    price = 0

    for y in range(len(map)):
        for x in range(len(map[0])):
            if (x, y) in deja_vu:
                continue
            price += price_region_b(map, x, y, deja_vu)

    return price


print("=-=-=-=-= AoC 2024 Day 12 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
