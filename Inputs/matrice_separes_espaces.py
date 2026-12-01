"""

Input :

abc 50 zae
86 eza eze

785 75 aze

Output :

[   i   j
    [
        ['abc', '50', 'zae'],
        ['86', 'eza', 'eze']
    ],
    [
        ['785', '75', 'aze']
    ]
]

"""

data = [[]]
i = 0
j = 0

# DEFINIR LE CHARACTERE POUR SPLIT
splitChar = ' '

with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
    for ligne in fichier:
        ligne = ligne.removesuffix("\n")
        # Separateur espace
        if ligne == "":
            data.append([])
            i += 1
            j = 0

        # Retour à la ligne
        else:
            data[i].append(ligne)
            data[i][j] = data[i][j].split(splitChar)
            j += 1