import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int


data = getInput.matriceBasique(" ")
for i in range(len(data)):
    data[i][1] = data[i][1].split(",")

def est_valide(ligne, springs):
    i = 0
    buffer = 0
    try:
        for c in ligne:
            if c == "#":
                buffer += 1
            else:
                if buffer > 0:
                    if buffer == springs[i]:
                        i += 1
                        buffer = 0
                    else:
                        return False
                buffer = 0
        if buffer > 0:
                    if buffer == springs[i]:
                        i += 1
                        buffer = 0
                    else:
                        return False
        return i == len(springs)
    except IndexError:
        return False

calls = {}

def backtrack(ligne, springs, i, bi, buffer):
    if (i, bi, buffer) in calls:
        return calls[(i, bi, buffer)]
    if i == len(ligne):
        if bi == len(springs) and buffer == 0:
            return 1
        elif bi == len(springs) - 1:
            return int(buffer == springs[bi])
        else:
            return 0
    c = 0
    for char in ["#", "."]:
        if ligne[i] == char or ligne[i] == "?":
            if char == "#":
                c += backtrack(ligne, springs, i+1, bi, buffer+1)
            else:
                if buffer == 0:
                    c += backtrack(ligne, springs, i+1, bi, 0)
                elif buffer > 0 and bi < len(springs) and buffer == springs[bi]:
                    c += backtrack(ligne, springs, i+1, bi+1, 0)
    calls[(i, bi, buffer)] = c
    return c


def solve_a():
    convert_str_array_to_int(data)
    sol = 0
    for ligne, springs in data:
        calls.clear()
        res = backtrack(list(ligne), springs, 0, 0, 0)
        sol += res
    return sol


def solve_b():
    for i in range(len(data)):
        data[i][0] = (5 * (data[i][0] + "?"))[:-1]
        data[i][1] = 5 * data[i][1]
    return solve_a()


print("=-=-=-=-= AoC 2023 Day 12 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())