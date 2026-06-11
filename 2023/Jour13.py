import Inputs.input as getInput


data = getInput.matriceSeparesEspaces(" ")
for i in range(len(data)):
    for j in range(len(data[i])):
        data[i][j] = data[i][j][0]

def symetrie_horizontale_a(carte):
    for i in range(len(carte) - 1):
        if carte[i] == carte[i+1]:
            # Lancement vérification
            for j in range(2, len(carte) - i):
                if i-j+1 >= 0 and carte[i + j] != carte[i - j + 1]:
                    break
            else:
                return i+1
    return 0

def nombre_differences(str1, str2):
    c = 0
    for i in range(len(str1)):
        if str1[i] != str2[i]:
            c += 1
    return c

def symetrie_horizontale_b(carte):
    for i in range(len(carte) - 1):
        tot_diff = 0
        for j in range(1, len(carte) - i):
            if i-j+1 >= 0:
                diff = nombre_differences(carte[i + j], carte[i - j + 1])
                tot_diff += diff
                if tot_diff > 1:
                    break
        else:
            if tot_diff == 1:
                return i+1
    return 0

def solve(symetrie_horizontale):
    solution = 0
    for carte in data:
        carte_verticale = []
        for i in range(len(carte[0])):
            carte_verticale.append("")
            for j in range(len(carte)):
                carte_verticale[i] += carte[j][i]
        # Recherche des symétries
        solution += symetrie_horizontale(carte) * 100
        solution += symetrie_horizontale(carte_verticale)
    return solution


def solve_a():
    return solve(symetrie_horizontale_a)


def solve_b():
    return solve(symetrie_horizontale_b)


print("=-=-=-=-= AoC 2023 Day 13 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())