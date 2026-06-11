import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.colonneBasique()

carte = [(["." for _ in range(20)]+[e for e in data[i]]+["." for _ in range(20)]) for i in range(len(data))]
for _ in range(20):
    carte.insert(0, ["." for _ in range(40+len(data[0]))])
    carte.append(["." for _ in range(40+len(data[0]))])
printMatrice(carte)


for _ in range(10):

    move = []

    for i in range(len(data)):

        for j in range(len(data[i])):

            pass