import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import json

data = getInput.colonneSeparesEspaces()[0]+[[[2]]]+[[[6]]]

for e in data:
    print(e)
print("---")
def compare(l1, l2):
    # print(l1, l2)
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

res = [data[0]]

for e in data[1::]:

    print(e)

    for j in range(len(res)):

        print("  ",res[j])
        print("  ",compare(res[j], e))

        if compare(res[j], e) == -1:

            res.insert(j, e)
            break

        if j == len(res)-1:
            res.append(e)
            break

for e in res:
    print(e)

print((res.index([[2]])+1)*(res.index([[6]])+1))