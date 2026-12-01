"""

Input :

5 0
4 8 6
8 4
5 4 6

Output :

[   i
    ['5', '0'], 
    ['4', '8', '6'], 
    ['8', '4']
]

"""

data = []
countEnter = 0
i = 0
j = 0

# DEFINIR LE CHARACTERE POUR SPLIT
splitChar = ' '

with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
    for ligne in fichier:
        ligne = ligne.removesuffix("\n")

        # Separateur espace
        if ligne == "":
            continue
        # Retour à la ligne
        else:
            data.append(ligne)
            data[i] = data[i].split(splitChar)
            i += 1