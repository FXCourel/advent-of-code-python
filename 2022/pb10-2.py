import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(' ')

s = 0
i = 0
x = 1
output = [["." for _ in range(40)]]

for e in data:

    if len(e) == 1:
        if x-1 <= (i%40) <= x+1:
            output[s][i%40] = "#"
        if (i) % 40 == 0:
            print(i, x, e)
            s+= 1
            output.append(["." for _ in range(40)])
        i += 1

    else:
        if x-1 <= (i%40) <= x+1:
            output[s][i%40] = "#"
        if (i) % 40 == 0:
            print(i, x, e)
            s+= 1
            output.append(["." for _ in range(40)])
        i += 1

        if x-1 <= (i%40) <= x+1:
            output[s][i%40] = "#"
        x += int(e[1])
        if (i) % 40 == 0:
            print(i, x, e)
            s+= 1
            output.append(["." for _ in range(40)])
        i+= 1

printMatrice(output)