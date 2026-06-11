import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data= getInput.ligneUnique(' ')[0]
data = str(data)
print(data)
rocks = [
    ["@@@@"],
    [".@.","@@@", ".@."],
    ["..@", "..@", "@@@"],
    ["@", "@", "@", "@"],
    ["@@", "@@"]
]

tetris = [["#" for _ in range(7)]]
for _ in range(4):
    tetris.append(["." for _ in range(7)])

n = 0

height = 0
n = 0

for i in range(2022):

    # printMatrice(tetris[::-1][0:10])
    # input()

    pos = []

    while not "#" in tetris[-1]:
        tetris.pop()

    if i == 902+1:
        print(len(tetris)-1)

    for _ in range(len(rocks[i%5])+3):
        tetris.append(["." for _ in range(7)])
    # try:
    #     while "#" in tetris[-len(rocks[i%5])-3]:
    #         tetris.append(["." for _ in range(7)])
    # except IndexError:
    #     tetris.append(["." for _ in range(7)])
    #     try:
    #         while "#" in tetris[-len(rocks[i%5])-3]:
    #             tetris.append(["." for _ in range(7)])
    #     except IndexError:
    #         tetris.append(["." for _ in range(7)])
    #         try:
    #             while "#" in tetris[-len(rocks[i%5])-3]:
    #                 tetris.append(["." for _ in range(7)])
    #         except IndexError:
    #             tetris.append(["." for _ in range(7)])

    for j in range(len(rocks[i%5])):
        for k in range(len(rocks[i%5][j])):
            # print(j, k)
            if rocks[i%5][j][k] == "@":
                pos.append([len(tetris)-1-j, 2+k])

    # printMatrice(tetris[::-1])
    # print(pos)

    #     tetris[-(j+1)] = (".."+rocks[i%5][j]+"....")[0:7]
        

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
            break


while not "#" in tetris[-1]:
    tetris.pop()
print(len(tetris)-1)