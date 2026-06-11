import Inputs.input as getInput
from Modules.convert_str_array_to_int import *

# REGEX:
# 1. 'Card .*: +' >> ' '
# 2. ' +' >> ' '
data = getInput.matriceDoubleSplit(" | "," ")
convert_str_array_to_int(data)


def solve_a():
    c=0
    for game in data:
        w = 0
        winning = []
        mid = False

        for num in game:
            if num == ['|']:
                mid = True
            elif not mid:
                winning.append(num)
            elif mid:
                if num in winning:
                    if w == 0:
                        w = 1
                    else:
                        w *= 2
        c += w
    return c


def solve_b():

    N = len(data)
    print(N)
    calls = [1] * N
    for i, game in enumerate(data):
        w = 0
        winning = []
        mid = False

        for num in game:
            if num == ['|']:
                mid = True
            elif not mid:
                winning.append(num)
            elif mid:
                if num in winning:
                    w += 1

        for j in range(w):
            calls[i+1+j] += calls[i]

    return sum(calls)



print("=-=-=-=-= AoC 2023 Day 4 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())