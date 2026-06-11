import Inputs.input as getInput
from Modules.convert_str_array_to_int import *

data = getInput.matriceBasique(' ')

s = 0
i = 1
x = 1

for e in data:

    if len(e) == 1:
        i += 1
        if (i+20) % 40 == 0:
            print(i, x, e)
            s+= i*x
    else:
        i += 1
        if (i+20) % 40 == 0:
            print(i, x, e)
            s+= i*x
        i+= 1
        x += int(e[1])
        if (i+20) % 40 == 0:
            print(i, x, e)
            s+= i*x
print(s)