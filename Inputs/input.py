import re

def colonneBasique():

    data = []
    i = 0

    with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
        for ligne in fichier:
            ligne = ligne.removesuffix("\n")
            data.append(ligne)
            i+=1

    return data

def colonneSeparesEspaces():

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

    return data

def ligneUnique(splitChar):

    with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
        data = re.split(splitChar, fichier.readline().removesuffix("\n"))

    return data

def matriceBasique(splitChar):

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

def matriceDoubleSplit(splitChar1, splitChar2):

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
                data[i] = re.split(splitChar1, data[i])
                for j in range(len(data[i])):
                    data[i][j] = re.split(splitChar2, data[i][j])

                i += 1

    return data

def matriceSeparesEspaces(splitChar):

    data = [[]]
    i = 0
    j = 0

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
                data[i][j] = re.split(splitChar, data[i][j])
                j += 1

    return data

def tableauDoubleEntree():

    data = []
    countEnter = 0
    i = 0
    j = 0

    with open("/home/francois-xavier/Code/Advent-of-Code-python/input.txt", "r") as fichier:
        for ligne in fichier:
            ligne = ligne.removesuffix("\n")
            data.append(list(ligne))
            i += 1

    return data

def dictionnaire(keys, splitKey, splitValues):

    data = []
    countEnter = 0
    i = 0
    j = 0

    return data