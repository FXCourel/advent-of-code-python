import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceDoubleSplit(' -> ', ',')
convert_str_array_to_int(data)
print(data)
h = []
for e in data:
    for ligne in e:
        h.append(ligne[1])
hmax = max(h)
cave = []
for i in range(hmax+2):
    cave.append(["." for _ in range(800)])
cave.append(["#" for _ in range(800)])
for e in data:
    for i in range(len(e)-1):
        if e[i][0] < e[i+1][0]:
            for x in range(e[i][0], e[i+1][0]+1):
                cave[e[i][1]][x] = "#"
        if e[i][0] > e[i+1][0]:
            for x in range(e[i][0], e[i+1][0]-1, -1):
                cave[e[i][1]][x] = "#"
        if e[i][1] < e[i+1][1]:
            for y in range(e[i][1], e[i+1][1]+1):
                cave[y][e[i][0]] = "#"
        if e[i][1] > e[i+1][1]:
            for y in range(e[i][1], e[i+1][1]-1, -1):
                cave[y][e[i][0]] = "#"

def printCave():
    global cave
    cav = cave.copy()
    for i in range(len(cav)):
        cav[i] = cav[i][375:550]
    printMatrice(cav)

printCave()
i = 0
while True:
    i+=1
    x = 500
    y = 0
    # print(i)
    # printCave()
    while True:
        # print(x, y)
        if cave[0][500] == 'o':
            print(i-1)
            exit()
        if cave[y+1][x] == ".":
            y += 1
            continue
        elif cave[y+1][x-1] == ".":
            y += 1
            x -= 1
            continue
        elif cave[y+1][x+1] == ".":
            y += 1
            x += 1
            continue
        else:
            cave[y][x] = "o"
            # print("BREAK", x, y)
            break