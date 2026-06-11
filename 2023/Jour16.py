import Inputs.input as getInput


map = getInput.colonneBasique()
RIGHT = (1, 0)
LEFT = (-1, 0)
UP = (0, -1)
DOWN = (0, 1)

X = len(map[0])
Y = len(map)
# print(map, X, Y)

def afficherMap():
    for y in range(Y):
        for x in range(X):
            if (x, y, RIGHT) in energized:
                print(">", end="")
            elif (x, y, LEFT) in energized:
                print("<", end="")
            elif (x, y, UP) in energized:
                print("^", end="")
            elif (x, y, DOWN) in energized:
                print("v", end="")
            else:
                print(map[y][x], end="")
        print()
    print()

energized = set()
beams = []

def step(x, y, direction, new_beams):
    if map[y][x] == '.':
        # print("ERROR", (x + direction[0], y + direction[1], direction))
        return (x + direction[0], y + direction[1], direction)
    elif map[y][x] == '/':
        if direction == RIGHT:
            return (x + UP[0], y + UP[1], UP)
        elif direction == LEFT:
            return (x + DOWN[0], y + DOWN[1], DOWN)
        elif direction == UP:
            return (x + RIGHT[0], y + RIGHT[1], RIGHT)
        elif direction == DOWN:
            return (x + LEFT[0], y + LEFT[1], LEFT)
    elif map[y][x] == '\\':
        if direction == RIGHT:
            return (x + DOWN[0], y + DOWN[1], DOWN)
        elif direction == LEFT:
            return (x + UP[0], y + UP[1], UP)
        elif direction == UP:
            return (x + LEFT[0], y + LEFT[1], LEFT)
        elif direction == DOWN:
            return (x + RIGHT[0], y + RIGHT[1], RIGHT)
    elif map[y][x] == '|':
        if direction == RIGHT or direction == LEFT:
            new_beams.append((x + DOWN[0], y + DOWN[1], DOWN))
            return (x + UP[0], y + UP[1], UP)
        elif direction == UP or direction == DOWN:
            return (x + direction[0], y + direction[1], direction)
    elif map[y][x] == '-':
        if direction == RIGHT or direction == LEFT:
            return (x + direction[0], y + direction[1], direction)
        elif direction == UP or direction == DOWN:
            new_beams.append((x + RIGHT[0], y + RIGHT[1], RIGHT))
            return (x + LEFT[0], y + LEFT[1], LEFT)

def whole_cycle(start_x, start_y, start_direction):
    beams = [(start_x, start_y, start_direction)]
    energized = set()
    energized.add((start_x, start_y, start_direction))
    while True:
        delete = []
        new_beams = []
        for i in range(len(beams)):
            x = beams[i][0]
            y = beams[i][1]
            next = step(x, y, beams[i][2], new_beams)
            beams[i] = next
        beams.extend(new_beams)
        for i in range(len(beams)):
            next = beams[i]
            if next[0] < 0 or next[0] >= X or next[1] < 0 or next[1] >= Y:
                delete.append(i)
            elif next in energized:
                delete.append(i)
            else:
                energized.add(next)
        for i in delete[::-1]:
            del beams[i]
        if len(beams) == 0:
            break

    cases = list(energized)
    cases = [(x, y) for x, y, _ in cases]
    return len(set(cases))


def solve_a():
    return whole_cycle(0, 0, RIGHT)


def solve_b():
    maxi = 0
    for y in range(Y):
        res = max(whole_cycle(0, y, RIGHT), whole_cycle(X - 1, y, LEFT))
        maxi = max(maxi, res)
    for x in range(X):
        res = max(whole_cycle(x, 0, DOWN), whole_cycle(x, Y - 1, UP))
        maxi = max(maxi, res)
    return maxi


print("=-=-=-=-= AoC 2023 Day 16 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())