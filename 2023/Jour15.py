import Inputs.input as getInput
from functools import cmp_to_key


data = getInput.ligneUnique(",")

boxes = {}

def hash(string):
    c = 0
    for lettre in string:
        c += ord(lettre)
        c *= 17
        c %= 256
    return c

def retirer(lens):
    box = hash(lens)
    if box in boxes and lens in boxes[box]:
        del boxes[box][lens]

def ajouter(lens, power):
    h = hash(lens)
    if h in boxes:
        if lens in boxes[h]:
            get = boxes[h][lens]
            boxes[h][lens] = (int(power), get[1])
            return
        boxes[h][lens] = (int(power), boxes[h]["count"])
        boxes[h]["count"] += 1
    else:
        boxes[h] = {"count": 1, lens: (int(power), 0)}


def solve_a():
    solution = 0
    for mot in data:
        solution += hash(mot)
    return solution


def solve_b():

    for instruction in data:
        if '-' in instruction:
            instruction = instruction.split('-')
            retirer(instruction[0])
        elif '=' in instruction:
            instruction = instruction.split('=')
            ajouter(instruction[0], instruction[1])

    solution = 0
    for box in boxes:
        del boxes[box]["count"]
        l = list(boxes[box].values())
        l.sort(key=cmp_to_key(lambda a, b: a[1] - b[1]))
        for i in range(len(l)):
            solution += (box + 1) * (i + 1) * l[i][0]

    return solution


print("=-=-=-=-= AoC 2023 Day 15 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())