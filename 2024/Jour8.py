import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():
    map = getInput.tableauDoubleEntree()
    width, height = len(map[0]), len(map)
    antinodes = set()
    for xa in range(width):
        for ya in range(height):
            for xb in range(width):
                for yb in range(height):
                    case_a = map[ya][xa]
                    case_b = map[yb][xb]
                    if xa == xb and ya == yb:
                        continue
                    elif case_a == "." or case_b == "." or case_a == "" or case_b == "":
                        continue
                    elif case_a == case_b:
                        antinode_1 = (xa, ya)
                        antinode_1 = (antinode_1[0] + xa - xb, antinode_1[1] + ya - yb)
                        if 0 <= antinode_1[0] < width and 0 <= antinode_1[1] < height:
                            antinodes.add(antinode_1)
                        antinode_2 = (xb, yb)
                        antinode_2 = (antinode_2[0] + xb - xa, antinode_2[1] + yb - ya)
                        if 0 <= antinode_2[0] < width and 0 <= antinode_2[1] < height:
                            antinodes.add(antinode_2)
    return len(antinodes)

def solve_b():
    map = getInput.tableauDoubleEntree()
    width, height = len(map[0]), len(map)
    antinodes = set()
    for xa in range(width):
        for ya in range(height):
            for xb in range(width):
                for yb in range(height):
                    case_a = map[ya][xa]
                    case_b = map[yb][xb]
                    if xa == xb and ya == yb:
                        continue
                    elif case_a == "." or case_b == "." or case_a == "" or case_b == "":
                        continue
                    elif case_a == case_b:
                        continuer = True
                        antinode_1 = (xa, ya)
                        while continuer:
                            if 0 <= antinode_1[0] < width and 0 <= antinode_1[1] < height:
                                antinodes.add(antinode_1)
                            else:
                                continuer = False
                            antinode_1 = (antinode_1[0] + xa - xb, antinode_1[1] + ya - yb)
                        continuer = True
                        antinode_2 = (xb, yb)
                        while continuer:
                            if 0 <= antinode_2[0] < width and 0 <= antinode_2[1] < height:
                                antinodes.add(antinode_2)
                            else:
                                continuer = False
                            antinode_2 = (antinode_2[0] + xb - xa, antinode_2[1] + yb - ya)
    return len(antinodes)


print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())