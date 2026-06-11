import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import json

data = getInput.colonneSeparesEspaces()

print(data)

def compare(l1, l2):
    print(l1, l2)
    if len(l1) == 0 and len(l2)==0:
        return 0
    elif len(l1) == 0:
        return 1
    elif len(l2) == 0:
        return -1
    for i in range(len(l1)):

        try:

            if type(l1[i]) is int and type(l2[i]) is int:
                if l1[i] < l2[i]:
                    return 1
                elif l1[i] > l2[i]:
                    return -1

            elif type(l1[i]) is list and type(l2[i]) is int:
                n = compare(l1[i], [l2[i]])
                if n: return n

            elif type(l1[i]) is int and type(l2[i]) is list:
                n = compare([l1[i]], l2[i])
                if n: return n

            elif type(l1[i]) is list and type(l2[i]) is list:
                n = compare(l1[i], l2[i])
                if n: return n

        except IndexError:
            return -1

    if len(l2) > len(l1):
        return 1

    return 0

s = 0
for j in range(1, len(data)+1):
    if compare(data[j-1][0],data[j-1][1]) != -1:
        print(f"Paire {j} OK")
        s += j
    else:
        print(f"Paire {j} NON")
print(s)