import Inputs.input as getInput
food = getInput.colonne_separes_espaces()
from Modules.convert_str_array_to_int import *
convert_str_array_to_int(food)
def somme(tab):
    n = 0
    for i in tab:
        n += i
    return n

c = 0
for _ in range(3):
    maxi = somme(food[0])
    j = 0
    for i in range(len(food)):
        n = somme(food[i])
        if n > maxi:
            maxi = n
            j = i
    c += maxi
    food[j] = [1]

print(c)