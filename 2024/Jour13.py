import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


# class Droite:
    
#     def __init__(self, d, point):
#         self.dx, self.dy = d
#         self.point = point
#         self.point2 = (point[0] + dx, point[1] + dy)

#     def intersect(self, other):
#         x1, y1 = self.point
#         x2, y2 = self.point2
#         x3, y3 = other.point
#         x4, y4 = other.point2
#         den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
#         if den == 0:
#             return None
#         t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
#         u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / den
#         return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def parse_input():
    
    data: list[str] = getInput.colonneSeparesEspaces()
    for i, e in enumerate(data):
        e[0] = (int(e[0][12:14]), int(e[0][18:20]))
        e[1] = (int(e[1][12:14]), int(e[1][18:20]))
        s = e[2].removeprefix("Prize: X=")
        x, y = s.split(", Y=")
        e[2] = (int(x), int(y))
    return data

def reach(d_a, d_b, target, max_steps):
    tokens = set()
    dx_a, dy_a = d_a
    dx_b, dy_b = d_b
    x, y = target
    for i in range(max_steps):
        x -= dx_a
        y -= dy_a
        if x < 0 or y < 0:
            break
        # print(i, x, y, x%dx_b, y%dy_b, x//dx_b, y//dy_b)
        if x % dx_b == 0 and y % dy_b == 0 and y // dy_b == x // dx_b:
            token_a = i + 1
            token_b = x // dx_b
            if token_a <= max_steps and token_b <= max_steps:
                # print("FOUND", token_a, token_b)
                tokens.add(token_a * 3 + token_b)
    x, y = target
    for i in range(max_steps):
        x -= dx_b
        y -= dy_b
        if x < 0 or y < 0:
            break
        if x % dx_a == 0 and y % dy_a == 0 and x // dx_a == y // dy_a:
            token_a = x // dx_a
            token_b = i + 1
            if token_a <= max_steps and token_b <= max_steps:
                # print("FOUND", token_a, token_b)
                tokens.add(token_a * 3 + token_b)
    return tokens


def solve_a():

    data = parse_input()
    count = 0
    for objective in data:
        print(objective)
        tokens = reach(objective[0], objective[1], objective[2], 100)
        if tokens:
            # print("FOUN", tokens)
            count += min(tokens)
            
    return count


def reach_op(d_a, d_b, target):
    t_x, t_y = target
    dx_a, dy_a = d_a
    dx_b, dy_b = d_b
    b = (t_x*dy_a-t_y*dx_a)//(dy_a*dx_b-dy_b*dx_a)
    a = (t_x*dy_b-t_y*dx_b)//(dy_b*dx_a-dx_b*dy_a)
    if dx_a*a+dx_b*b==t_x and dy_a*a+dy_b*b==t_y:
        # print("FOUND", a, b)
        return 3*a+b
    else:
        # print("NOPE")
        return 0



def solve_b():

    ADD = 10000000000000
    data = parse_input()
    count = 0
    for objective in data:
        # print(objective)
        tokens = reach_op(objective[0], objective[1], (objective[2][0] + ADD, objective[2][1] + ADD))
        if tokens:
            count += tokens
            
    return count


print("=-=-=-=-= AoC 2024 Day 13 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
