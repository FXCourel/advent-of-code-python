import Inputs.input as getInput
from Modules.convert_str_array_to_int import *

data = getInput.matrice_double_split(',', '-')
convert_str_array_to_int(data)
points = 0
for i in range(len(data)):
    for j in range(data[i][0][0], data[i][0][1]+1):
        if data[i][1][0] <= j <= data[i][1][1]:
            points += 1
            break
print(points)