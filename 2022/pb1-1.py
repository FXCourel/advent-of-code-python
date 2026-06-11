import Inputs.input as getInput
food = getInput.colonne_separes_espaces()
from Modules.convert_str_array_to_int import *

convert_str_array_to_int(food)
print(food)

def somme(tab):
    n = 0
    for i in tab:
        n += i
    return n

maxi = somme(food[0])
for e in food:
    n = somme(e)
    if n > maxi:
        maxi = n

print(maxi)