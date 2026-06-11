import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(',')
convert_str_array_to_int(data)
print(data)

for pierre in data:

    pierre[0] += 2
    pierre[1] += 2
    pierre[2] += 2

s = 0

print(data)

for pierre in data:

    if not [pierre[0]+1, pierre[1], pierre[2]] in data:
        s += 1

    if not [pierre[0]-1, pierre[1], pierre[2]] in data:
        s += 1

    if not [pierre[0], pierre[1]+1, pierre[2]] in data:
        s += 1

    if not [pierre[0], pierre[1]-1, pierre[2]] in data:
        s += 1

    if not [pierre[0], pierre[1], pierre[2]+1] in data:
        s += 1

    if not [pierre[0], pierre[1], pierre[2]-1] in data:
        s += 1

print(s)