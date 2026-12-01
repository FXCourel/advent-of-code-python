"""

Input :

50
70
80
80560
0
6056

Output :

['50', '70', '80', '80560', '0', '6056']

"""

data = []
i = 0

with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
    for ligne in fichier:
        ligne = ligne.removesuffix("\n")
        data.append(ligne)
        i+=1