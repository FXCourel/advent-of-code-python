from Modules.convert_str_array_to_int import *
import re

def matrice_basique():

    data = []
    countEnter = 0
    i = 0
    j = 0

    with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
        for ligne in fichier:
            ligne = ligne.removesuffix("\n")

            # Separateur espace
            if ligne == "":
                continue
            # Retour à la ligne
            else:
                data.append(ligne)
                i += 1
            if i >= 8:
                break

    return data

def matrice_basique2(splitChar):

    data = []
    countEnter = 0
    i = 0
    j = 0

    with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
        for ligne in fichier:
            ligne = ligne.removesuffix("\n")

            # Separateur espace
            if ligne == "":
                continue
            # Retour à la ligne
            else:
                data.append(ligne)
                data[i] = re.split(splitChar, data[i])
                i += 1

    return data

crates = [[] for i in range(9)]
data = matrice_basique()
for i in range(7,-1,-1):
    for j in range(9):
        if data[i][4*j+1] != ' ':
            crates[j].append(data[i][4*j+1])
print(crates)
instructions = matrice_basique2(' ')
convert_str_array_to_int(instructions)

for k in range(9, len(instructions)):
    tour = []
    for l in range(instructions[k][1]):
        tour.insert(0, crates[instructions[k][3]-1].pop())
    crates[instructions[k][5]-1] += tour
print([crates[i].pop() for i in range(9)])
