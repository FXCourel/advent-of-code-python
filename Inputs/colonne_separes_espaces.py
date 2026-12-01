"""

Input :

50

70
80

80560
0
6056

Output :

[   i
    ['50'],
    ['70', '80'],
    ['80560', '0', '6056']
]

"""

data = [[]]
countEnter = 0
i = 0

with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
    for ligne in fichier:
        ligne = ligne.removesuffix("\n")
        # Separateur espace
        if ligne == "":
            data.append([])
            i += 1

        # Retour à la ligne
        else:
            data[i].append(ligne)