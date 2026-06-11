import Inputs.input as getInput
from math import lcm


data = getInput.matriceDoubleSplit(" = \(", ", ")
moves = data.pop(0)[0][0]
dic = {case[0][0]: (case[1][0], case[1][1][:3]) for case in data}
N = len(moves)


def solve_a():
    finished = False
    turn = 0
    case = "AAA"
    while case != "ZZZ":
        move = 0 if moves[turn % N] == "L" else 1
        case = dic[case][move]
        turn += 1
    return turn


def solve_b():
    cases = [e for e in dic if e[-1] == "A"]
    cycle = [None for e in cases]
    turn = 0
    while True:
        move = 0 if moves[turn % N] == "L" else 1
        for i in range(len(cases)):
            nextturn = dic[cases[i]][move]
            f = nextturn + str(turn % N)
            if nextturn[-1] == "Z":
                cycle[i] = turn + 1
            cases[i] = nextturn
        turn += 1
        if all(cy for cy in cycle):
            return lcm(*cycle)



print("=-=-=-=-= AoC 2023 Day 8 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())