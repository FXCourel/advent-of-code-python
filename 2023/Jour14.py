import Inputs.input as getInput


data = getInput.colonneBasique()
N = len(data)
for i in range(N):
    data[i] = list(data[i])

class Carte():

    def __init__(self, carte) -> None:
        self.carte = "".join(["".join(e) for e in carte])

    def __eq__(self, __value: object) -> bool:
        self.carte == __value.carte

    def __hash__(self) -> int:
        return hash(self.carte)

    def __str__(self) -> str:
        return self.carte

NORTH = (-1, 0)
SOUTH = (1, 0)
WEST = (0, -1)
EAST = (0, 1)
dirs = [NORTH, WEST, SOUTH, EAST]

def move_line(data, i, direction):
    moved = False
    for j in range(len(data[i])):
        if data[i][j] == 'O' and data[i+direction[0]][j+direction[1]] == '.':
            data[i][j] = '.'
            data[i+direction[0]][j+direction[1]] = 'O'
            moved = True
    return moved

def move_column(data, j, direction):
    moved = False
    for i in range(N):
        if data[i][j] == 'O' and data[i+direction[0]][j+direction[1]] == '.':
            data[i][j] = '.'
            data[i+direction[0]][j+direction[1]] = 'O'
            moved = True
    return moved

def tilt_line(data, i, direction):
    moved = True
    if direction == NORTH:
        while moved and i > 0:
            moved = move_line(data, i, direction)
            i -= 1
    elif direction == SOUTH:
        while moved and i < N-1:
            moved = move_line(data, i, direction)
            i += 1
    elif direction == WEST:
        while moved and i > 0:
            moved = move_column(data, i, direction)
            i -= 1
    elif direction == EAST:
        while moved and i < len(data[i])-1:
            moved = move_column(data, i, direction)
            i += 1

def count():
    solution = 0
    for i in range(N):
        solution += data[i].count('O') * (N-i)
    return solution



def solve_a():
    for i in range(N):
        tilt_line(data, i, NORTH)
    return count()


def solve_b():
    deja_vu = {}
    k = 0
    while k < 4_000_000_000:
        direction = dirs[k % 4]
        if direction == NORTH:
            for i in range(N):
                tilt_line(data, i, direction)
        elif direction == SOUTH:
            for i in range(N-1, -1, -1):
                tilt_line(data, i, direction)
        elif direction == WEST:
            for i in range(N):
                tilt_line(data, i, direction)
        elif direction == EAST:
            for i in range(N-1, -1, -1):
                tilt_line(data, i, direction)
        if k % 4 == 3:
            c = Carte(data)
            if c.carte in deja_vu:
                delta = k - deja_vu[c.carte]
                mult = (4_000_000_000 - k) // delta
                k += mult * delta
            else:
                deja_vu[c.carte] = k
        k += 1
    return count()


print("=-=-=-=-= AoC 2023 Day 14 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())