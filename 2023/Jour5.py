import Inputs.input as getInput
from Modules.convert_str_array_to_int import *


def intersection_entiers(a1, a2, b1, b2):
    if a1 <= b1 and a2 >= b2:
        return [b1, b2]
    if a1 >= b1 and a2 <= b2:
        return [a1, a2]
    if a1 <= b1 and a2 >= b1:
        return [b1, a2]
    if a1 <= b2 and a2 >= b2:
        return [a1, b2]
    return None


def solve_a():

    data = getInput.matriceSeparesEspaces(" ")
    convert_str_array_to_int(data)

    numbers = data[0][0][1:]

    for transition in data[1:]:
        changed = [False] * len(numbers)

        for mapping in transition[1:]:
            dest = mapping[0]
            source = mapping[1]
            lenght = mapping[2]
            for graine in range(len(numbers)):
                if changed[graine]:
                    continue
                if numbers[graine] >= source and numbers[graine] < source + lenght:
                    numbers[graine] = dest + numbers[graine] - source
                    changed[graine] = True

    return min(numbers)


def solve_b():

    data = getInput.matriceSeparesEspaces(" ")
    convert_str_array_to_int(data)

    numbers = data[0][0][1:]
    seeds = [sorted([numbers[i], numbers[i] + numbers[i+1] - 1]) for i in range(0, len(numbers), 2)]
    numbers = seeds

    for transition in data[1:]:
        changed = [False] * len(numbers)

        for mapping in transition[1:]:
            dest = mapping[0]
            source = mapping[1]
            lenght = mapping[2]
            graine = 0
            while graine < len(numbers):
                if changed[graine]:
                    graine += 1
                    continue
                intersection = intersection_entiers(numbers[graine][0], numbers[graine][1], source, source + lenght - 1)
                if intersection is not None:
                    if intersection == numbers[graine]:
                        numbers[graine] = [dest + numbers[graine][0] - source, dest + numbers[graine][1] - source]
                        changed[graine] = True
                    elif intersection[0] == numbers[graine][0]:
                        separation = intersection[1]

                        numbers.insert(graine + 1, [separation + 1, numbers[graine][1]])
                        changed.insert(graine + 1, False)
                        numbers[graine] = [dest + numbers[graine][0] - source, dest + separation - source]
                        changed[graine] = True
                    elif intersection[1] == numbers[graine][1]:
                        separation = intersection[0]
                        numbers.insert(graine + 1, [numbers[graine][0], separation - 1])
                        changed.insert(graine + 1, False)
                        numbers[graine] = [dest + separation - source, dest + numbers[graine][1] - source]
                        changed[graine] = True
                    else:
                        separation1 = intersection[0]
                        separation2 = intersection[1]
                        numbers.insert(graine + 1, [numbers[graine][0], separation1 - 1])
                        changed.insert(graine + 1, False)
                        numbers.insert(graine + 2, [separation2 + 1, numbers[graine][1]])
                        changed.insert(graine + 2, False)
                        numbers[graine] = [dest + separation1 - source, dest + separation2 - source]
                        changed[graine] = True

                graine += 1

    min = numbers[0][0]
    for interval in numbers:
        if interval[0] < min:
            min = interval[0]
    return min



print("=-=-=-=-= AoC 2023 Day 5 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())