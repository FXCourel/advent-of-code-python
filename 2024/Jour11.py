import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def blink(stones: dict) -> int:

    new_stones = {}

    def add_stone(stone: int, count: int):
        if stone in new_stones:
            new_stones[stone] += count
        else:
            new_stones[stone] = count

    for stone, n_stone in stones.items():
        if stone == 0:
            add_stone(1, n_stone)
        elif (longueur := len(string := str(stone))) % 2 == 0:
            stone_left = int(string[:longueur // 2])
            stone_right = int(string[longueur // 2:])
            add_stone(stone_left, n_stone)
            add_stone(stone_right, n_stone)
        else:
            add_stone(stone * 2024, n_stone)

    return new_stones


def blink_n_times(stones: dict, n: int) -> int:

    for _ in range(n):
        stones = blink(stones)

    return sum(stones.values())


def solve_a():

    stones_line = getInput.ligneUnique(" ")
    convert_str_array_to_int(stones_line)
    stones = {s: 1 for s in stones_line}

    return blink_n_times(stones, 25)

def solve_b():

    stones_line = getInput.ligneUnique(" ")
    convert_str_array_to_int(stones_line)
    stones = {s: 1 for s in stones_line}

    return blink_n_times(stones, 75)


print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
