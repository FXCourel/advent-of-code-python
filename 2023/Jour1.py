import Inputs.input as getInput
from Modules.convert_str_array_to_int import *


def solve_a():
    data = getInput.colonneBasique()
    a = "1234567890"
    c=0
    for e in data:
        y = []
        for t in e :
            if t in a:
                if y == []:
                    y = [t, t]
                else:
                    y[1] = t
        c+=int(y[0] + y[1])

    return c

def solve_b():
    data = getInput.colonneBasique()
    a = "1234567890"
    b = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six" : "6", "seven": "7", "eight": "8", "nine": "9"}
    c=0
    for e in data:
        y = []
        z = ""
        for t in e :
            z += t
            if z in b:
                if y == []:
                    y = [b[z], b[z]]
                else:
                    y[1] = b[t]
                continue
            if t in a:
                if y == []:
                    y = [t, t]
                else:
                    y[1] = t
            if z[-3:] in b:
                if y == []:
                    y = [b[z[-3:]], b[z[-3:]]]
                else:
                    y[1] = b[z[-3:]]
            if z[-4:] in b:
                if y == []:
                    y = [b[z[-4:]], b[z[-4:]]]
                else:
                    y[1] = b[z[-4:]]
            if z[-5:] in b:
                if y == []:
                    y = [b[z[-5:]], b[z[-5:]]]
                else:
                    y[1] = b[z[-5:]]
        c+=int(y[0] + y[1])

    return c



print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())