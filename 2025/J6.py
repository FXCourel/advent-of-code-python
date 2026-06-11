import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    def func(list):
        if list[-1] == '+':
            numbers = [int(v) for v in list[:-1]]
            return sum(numbers)
        elif list[-1] == '*':
            prod = 1
            numbers = [int(v) for v in list[:-1]]
            for v in numbers:
                prod *= v
            return prod
        print("Unknown operation", list)


    data = getInput.matriceBasique(' ')
    for l in data:
        while '' in l:
            l.remove('')
    return sum(func([e[i] for e in data]) for i in range(len(data[0])))


def solve_b():

    def func(list):
        if list[-1][0] == '+':
            numbers = [int(v) for v in list[:-1]]
            return sum(numbers)
        elif list[-1][0] == '*':
            prod = 1
            numbers = [int(v) for v in list[:-1]]
            for v in numbers:
                prod *= v
            return prod
        print("Unknown operation", list)

    data = getInput.colonneBasique()
    cut_at = []
    for i in range(len(data[-1]) - 1):
        if data[-1][i+1] in ('+', '*'):
            cut_at.append(i)
    for k in cut_at:
        for i in range(len(data)):
            data[i] = data[i][:k] + 'X' + data[i][k+1:]
    data = [line.split('X') for line in data]
    sumn = 0
    for i in range(len(data[0])):
        l = [e[i] for e in data]
        max_len = max(len(x) for x in l)
        l2 = []
        for j in range(max_len):
            col = ''
            for x in l[:-1]:
                if j < len(x) and x[j] != ' ':
                    col += x[j]
            l2.append(col)
        l2.append(l[-1])
        l = l2

        # print(l)
        sumn += func(l)
    # print(l)
    return sumn


print("=-=-=-=-= AoC 2025 Day X =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
