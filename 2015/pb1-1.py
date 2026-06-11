import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
data = getInput.matrice_basique('x')
convert_str_array_to_int(data)
papier = 0
for cadeau in data:
    cote = [2*(cadeau[0]+cadeau[1]),2*(cadeau[2]+cadeau[1]),2*(cadeau[0]+cadeau[2])]
    papier += min(cote)
    papier += cadeau[0]*cadeau[1]*cadeau[2]
print(papier)