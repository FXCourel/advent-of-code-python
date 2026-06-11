"""

Input :

abc,50,83,3,4,53,3244,sdz,a,65

Output :

['abc', '50', '83', '3', '4', '53', '3244', 'sdz', 'a', '65']

"""

with open("/home/francois-xavier/Documents/Code/AoC/Python/input.txt", "r") as fichier:
    charSplit = ','
    data = fichier.readline().removesuffix("\n").split(charSplit)

