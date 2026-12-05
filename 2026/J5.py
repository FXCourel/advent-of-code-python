import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import sys

sys.setrecursionlimit(10000000)

def apply_op(counter, op):
    if op == 'oct':
        return int(oct(counter).removeprefix('0o'))
    if op == 'bksp':
        return int(str(counter)[:-1]) if len(str(counter)) > 1 else 0
    if op[0] == '*':
        return counter * int(op[1:])
    if op[0] == '/':
        return counter // int(op[1:])
    if len(op) > 1 and op[1] == '-':
        return int(str(counter).replace(op[0], op[3]))
    else:
        return counter * 10 + int(op)

def rec(counter: int, buttons, remaining, s: set):
    s.add(counter)
    if remaining <= 0:
        return
    for b in buttons:
        rec(apply_op(counter, b), buttons, remaining - 1, s)

def explore(counter: int, buttons, s: set):
    if counter in s:
        return
    s.add(counter)
    for b in buttons:
        res = apply_op(counter, b)
        if len(str(res)) > 4:
            res = counter
        explore(res, buttons, s)

def solve_a():

    data = getInput.ligneUnique(' ')

    s = set()
    buttons = []

    for button in data:
        buttons.append(button[1:-1])

    rec(0, buttons, 3, s)

    return sum(s)


def solve_b():

    data = getInput.ligneUnique(' ')
    
    s = set()
    buttons = []

    for button in data:
        buttons.append(button[1:-1])

    explore(0, buttons, s)

    return sum(s)


print("=-=-=-=-= AoC 2026 Day 5 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
