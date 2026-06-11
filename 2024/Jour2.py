import Inputs.input as getInput
from Modules.convert_str_array_to_int import *


def check_report(report: list[int]):
    isAscending = (report[0] < report[1])
    if all(is_valid_step(x, y, isAscending) for x, y in zip(report, report[1:])):
        return True
    return False


def is_valid_step(x, y, is_ascending):
    if is_ascending and x > y:
        return False
    elif not is_ascending and x < y:
        return False
    elif abs(x - y) not in [1, 2, 3]:
        return False
    return True


def solve_a():
    c = 0
    data: list[list] = getInput.matriceBasique(" ")
    convert_str_array_to_int(data)
    for report in data:
        if check_report(report):
            c += 1

    return c


def solve_b():
    c = 0
    data: list[list] = getInput.matriceBasique(" ")
    convert_str_array_to_int(data)
    for report in data:
        if check_report(report):
            c += 1
        else:
            # Try removing one element
            for i in range(len(report)):
                removed_element = report.pop(i)
                if check_report(report):
                    c += 1
                    break
                report.insert(i, removed_element)

    return c


print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
