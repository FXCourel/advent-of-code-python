import Inputs.input as getInput
from Modules.convert_str_array_to_int import *

data = getInput.colonne_basique()
print(data)
c = 0
for i in range(len(data)):
    for j in range(len(data[i])):
        n = data[i][j]
        print(i, j, n)
        if i == 0 or i==len(data) or j == 0 or j == len(data[i]):
            c += 1
            continue
        Ub = False
        Db = False
        Rb = False
        Lb = False
        for U in range(0, i):
            if data[U][j] >= n:
                Ub = True
                break
        for D in range(i+1, len(data)):
            if data[D][j] >= n:
                Db = True
                break
        for L in range(0, j):
            if data[i][L] >= n:
                Lb = True
                break
        for R in range(j+1, len(data[i])):
            if data[i][R] >= n:
                Rb = True
                break
        print(Ub, Db, Rb, Lb)
        if not (Ub and Db and Rb and Lb):
            c += 1
print(c)