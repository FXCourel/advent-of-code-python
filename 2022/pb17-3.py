import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data= getInput.ligneUnique(' ')[0]
rocks = [
    ["@@@@"],
    [".@.","@@@", ".@."],
    ["..@", "..@", "@@@"],
    ["@", "@", "@", "@"],
    ["@@", "@@"]
]


# INPUT
istart = 902
hstart = 1414
iarrivee = 9502
harrivee = 14934
di = iarrivee-istart
dh = harrivee-hstart
print(di, dh)
# input()
amount = 1000000000000


cycles = []

tetris = [["#" for _ in range(7)]]
for _ in range(4):
    tetris.append(["." for _ in range(7)])

n = 0

height = 0
n = 0
i = 0
while i < amount:

    # printMatrice(tetris[::-1])
    # input()



    pos = []

    while not "#" in tetris[-1]:
        tetris.pop()
    # print(i, len(tetris)-1+height)

    for _ in range(len(rocks[i%5])+3):
        tetris.append(["." for _ in range(7)])

    for j in range(len(rocks[i%5])):
        for k in range(len(rocks[i%5][j])):
            # print(j, k)
            if rocks[i%5][j][k] == "@":
                pos.append([len(tetris)-1-j, 2+k])

    # printMatrice(tetris[::-1])
    # print(pos)
        

    while True:


        instruction = data[n%len(data)]
        n += 1
        # print(instruction)

        if instruction == ">":

            move = True

            for p in pos:

                if p[1] + 1 > 6:
                    move = False
                    break
                elif tetris[p[0]][p[1]+1] == "#":
                    move = False
                    break

            if move:

                for p in pos:

                    p[1] += 1

        elif instruction == "<":

            move = True

            for p in pos:

                if p[1] - 1 < 0:
                    move = False
                    break
                elif tetris[p[0]][p[1]-1] == "#":
                    move = False
                    break

            if move:

                for p in pos:

                    p[1] -= 1

        # Descente

        move = True
        for p in pos:
            if tetris[p[0]-1][p[1]] == "#":
                move = False
        if move:
            for p in pos:
                p[0] -= 1
        else:
            for p in pos:
                tetris[p[0]][p[1]] = "#"

            # if (n%len(data), i%5, pos[0][1]) in cycles:
            #     print("CYCLE TROUVE")
            #     print(i)
            #     print(n%len(data), i%5, pos[0][1]) 
            #     print(cycles.index((n%len(data), i%5, pos[0][1])))
            #     printMatrice(tetris[::-1][0:10])

            #     cycle = (n%len(data), i%5, pos[0][1])

            #     while not "#" in tetris[-1]:
            #         tetris.pop()
            #     print(len(tetris)-1)
            #     exit()
            # else:
            #     cycles.append((n%len(data), i%5, pos[0][1]))
            break
    if i == istart:
        print("FOUND ISTART")
        i += di * ((amount-istart-1) // di)
        height = dh * ((amount-istart-1) // di)
        print("OUT", i)
        printMatrice(tetris[::-1][0:10])
        print(len(tetris)-1+height)
    i += 1
    

while not "#" in tetris[-1]:
    tetris.pop()
print(len(tetris)-1+height)