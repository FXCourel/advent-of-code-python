import Inputs.input as getInput
from Modules.convert_str_array_to_int import *


def solve_a():

    count_xmas = 0

    def check_from_X(matrix, x, y):

        if matrix[y][x] != "X":
            return 0

        def check(dx, dy):
            try:
                location_M = matrix[y + dy][x + dx]
                location_A = matrix[y + 2*dy][x + 2*dx]
                location_S = matrix[y + 3*dy][x + 3*dx]
                if x + 3*dx < 0 or y + 3*dy < 0:
                    return 0
                if (location_M, location_A, location_S) == ("M", "A", "S"):
                    return 1
                return 0
            except IndexError:
                return 0

        directions = [(-1, -1), (0, -1), (1, -1),
                      (-1, 0),           (1, 0),
                      (-1, 1),  (0, 1),  (1, 1)]

        return sum(check(dx, dy) for dx, dy in directions)

    data = getInput.tableauDoubleEntree()
    height = len(data)
    width = len(data[0])
    for y in range(height):
        for x in range(width):
            count_xmas += check_from_X(data, x, y)

    return count_xmas


enabled = True


def solve_b():

    count_xmas = 0

    def check_from_A(matrix, x, y):
        
        if matrix[y][x] != "A":
            return 0
        
        return int(
            (matrix[y - 1][x - 1], matrix[y + 1][x + 1]) in [("M", "S"), ("S", "M")] and
            (matrix[y - 1][x + 1], matrix[y + 1][x - 1]) in [("M", "S"), ("S", "M")]
        )

    data = getInput.tableauDoubleEntree()
    height = len(data)
    width = len(data[0])
    for y in range(1, height - 1):
        for x in range(1, width - 1):
            count_xmas += check_from_A(data, x, y)

    return count_xmas


print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
