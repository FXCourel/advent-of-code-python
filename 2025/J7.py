import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.tableauDoubleEntree()
    indices = [data[0].index('S')]
    s = 0
    for i in range(1, len(data)):
        print(i)
        l = data[i]
        new_indices = []
        for idx in indices:
            if l[idx] == '^':
                s += 1
            if idx > 0 and l[idx] == '^':
                new_indices.append(idx - 1)
            if idx < len(l) - 1 and l[idx] == '^':
                new_indices.append(idx + 1)
            if l[idx] == '.':
                new_indices.append(idx)
        indices = new_indices
        
    return len(indices)


def solve_b():

    data = getInput.tableauDoubleEntree()
    # indices = [data[0].index('S')]
    indices = {data[0].index('S'): 1}
    s = 0
    for i in range(1, len(data)):
        l = data[i]
        new_indices = {}
        for idx in indices:
            val = indices[idx]
            if l[idx] == '^':
                s += 1
            if idx > 0 and l[idx] == '^':
                if idx - 1 not in new_indices:
                    new_indices[idx - 1] = 0
                new_indices[idx - 1] += val
            if idx < len(l) - 1 and l[idx] == '^':
                if idx + 1 not in new_indices:
                    new_indices[idx + 1] = 0
                new_indices[idx + 1] += val
            if l[idx] == '.':
                if idx not in new_indices:
                    new_indices[idx] = 0
                new_indices[idx] += val
        indices = new_indices
        
    return sum(indices.values())


print("=-=-=-=-= AoC 2025 Day X =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
