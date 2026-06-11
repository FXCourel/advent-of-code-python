import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from copy import deepcopy

data = getInput.matriceBasique(" ")
convert_str_array_to_int(data)

def exists(liste):
    for e in liste:
        if e:
            return True
    return False


def solve_a():

    c = 0
    data_c = deepcopy(data)
    for ligne in data_c:
        last_values = []
        while exists(ligne):
            for i in range(len(ligne) - 1):
                ligne[i] = ligne[i + 1] - ligne[i]
            last_values.append(ligne.pop())

        last_values.append(0)
        for i in range(len(last_values) - 2, -1, -1):
            last_values[i] += last_values[i + 1]
        c += last_values[0]

    return c


def solve_b():

    c = 0
    for ligne in data:
        last_values = [ligne[0]]
        while exists(ligne):
            for i in range(len(ligne) - 1):
                ligne[i] = ligne[i + 1] - ligne[i]
            ligne.pop()
            last_values.append(ligne[0])

        for i in range(len(last_values) - 2, -1, -1):
            last_values[i] -= last_values[i + 1]
        c += last_values[0]

    return c



print("=-=-=-=-= AoC 2023 Day 9 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())