import Inputs.input as getInput
points = 0
data = getInput.matrice_basique(None)

for e in data:
    if e[0] == 'A' and e[1] == 'X':
        points += 3
    if e[0] == 'A' and e[1] == 'Y':
        points += 4
    if e[0] == 'A' and e[1] == 'Z':
        points += 8
    if e[0] == 'B' and e[1] == 'X':
        points += 1
    if e[0] == 'B' and e[1] == 'Y':
        points += 5
    if e[0] == 'B' and e[1] == 'Z':
        points += 9
    if e[0] == 'C' and e[1] == 'X':
        points += 2
    if e[0] == 'C' and e[1] == 'Y':
        points += 6
    if e[0] == 'C' and e[1] == 'Z':
        points += 7
print(points)