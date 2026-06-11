import Inputs.input as getInput
from functools import cmp_to_key
from copy import deepcopy


data = getInput.matriceBasique(" ")

order = []

def comp(carte1, carte2):
    if carte1[2] > carte2[2]:
        return 1
    if carte1[2] < carte2[2]:
        return -1
    for i in range(5):
        if order.index(carte1[0][i]) < order.index(carte2[0][i]):
            return 1
        if order.index(carte1[0][i]) > order.index(carte2[0][i]):
            return -1
    return 0

def combinaison(carte):
    s = set(carte)
    # Five of a kind
    if len(s) == 1:
        return 9
    # Four of a kind and full house
    if len(s) == 2:
        if carte.count(carte[0]) in [1, 4]:
            return 8
        return 7
    # Three of a kind and two pairs
    if len(s) == 3:
        for c in s:
            if carte.count(c) == 3:
                return 4
        return 3
    # One pair
    if len(s) == 4:
        return 2
    return 1

def replace_indexes(carte, indexes, c):
    carte = list(carte)
    for i in indexes:
        carte[i] = c
    return "".join(carte)

def combinaison2(carte):
    if not "J" in carte:
        return combinaison(carte)
    else:
        carte = list(carte)
        maxi = 1
        indexes = [i for i, c in enumerate(carte) if c == "J"]
        for c in order:
            carte = replace_indexes(carte, indexes, c)
            maxi = max(maxi, combinaison(carte))
        return maxi

def solve(func_combinaison):
    data_m = deepcopy(data)
    for carte in data_m:
        # print(combinaison(carte[0]))
        carte.append(func_combinaison(carte[0]))
    data_m.sort(key=cmp_to_key(comp))
    c=0
    for i, e in enumerate(data_m):
        c += int(e[1]) * (i + 1)
    return c


def solve_a():
    global order
    order = ["A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2"]
    return solve(combinaison)


def solve_b():
    global order
    order = ["A", "K", "Q", "T", "9", "8", "7", "6", "5", "4", "3", "2", "J"]
    return solve(combinaison2)



print("=-=-=-=-= AoC 2023 Day 7 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())