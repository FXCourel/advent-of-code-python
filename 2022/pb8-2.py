import Inputs.input as getInput
from Modules.convert_str_array_to_int import *

data = getInput.colonne_basique()
print(data)
c = 0
scenic = []
for i in range(len(data)):
    for j in range(len(data[i])):
        n = data[i][j]
        print(i, j, n)
        if i == 0 or i==len(data) or j == 0 or j == len(data[i]):
            c += 1
            continue
        Ub = 0
        Db = 0
        Rb = 0
        Lb = 0
        for U in range(i-1, -1, -1):
            if data[U][j] >= n:
                Ub += 1
                break
            Ub += 1
        for D in range(i+1, len(data)):
            if data[D][j] >= n:
                Db += 1
                break
            Db += 1
        for L in range(j-1, -1, -1):
            if data[i][L] >= n:
                Lb += 1
                break
            Lb += 1
        for R in range(j+1, len(data[i])):
            if data[i][R] >= n:
                Rb += 1
                break
            Rb += 1
        scenic.append(Ub*Db*Lb*Rb)
print(c)
print(max(scenic))