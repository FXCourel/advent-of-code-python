import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def calculate_score(disk):
    return sum(i * disk[i] if isinstance(disk[i], int) else 0 for i in range(len(disk)))


def solve_a():
    disk = list(getInput.colonneBasique()[0])
    convert_str_array_to_int(disk)
    disk_unfolded = []
    free_space = 0
    for i in range(len(disk)):
        if i % 2 == 1:
            for j in range(disk[i]):
                disk_unfolded.append(".")
                free_space += 1
        else:
            id = i // 2
            for j in range(disk[i]):
                disk_unfolded.append(id)
    print(disk_unfolded)

    insert_index = 0

    while free_space:
        last = disk_unfolded.pop()
        if last == ".":
            free_space -= 1
        else:
            while disk_unfolded[insert_index] != ".":
                insert_index += 1
            disk_unfolded[insert_index] = last
            free_space -= 1

    print(disk_unfolded)

    return calculate_score(disk_unfolded)


def solve_b():
    disk = list(getInput.colonneBasique()[0])
    convert_str_array_to_int(disk)

    disk_unfolded = []
    files_starts = {}
    free_space = 0
    for i in range(len(disk)):
        if i % 2 == 1:
            for j in range(disk[i]):
                disk_unfolded.append(".")
                free_space += 1
        else:
            id = i // 2
            files_starts[id] = len(disk_unfolded)
            for j in range(disk[i]):
                disk_unfolded.append(id)

    def find_insert_space(max_index, size):
        for i in range(max_index):
            if all(disk_unfolded[i + j] == "." for j in range(size)):
                return i
        return None

    for i in range(len(files_starts) - 1, -1, -1):
        print(f"{i} / {len(files_starts)}")
        index = find_insert_space(files_starts[i], disk[i * 2])
        if index is not None:
            size = disk[i * 2]
            for j in range(size):
                disk_unfolded[index + j] = i
            for j in range(size):
                disk_unfolded[files_starts[i] + j] = "."

    return calculate_score(disk_unfolded)


print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
