import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


HEIGHT = 7
WIDTH = 11
HEIGHT = 103
WIDTH = 101


class Robot:
    
    def __init__(self, position, velocity):
        self.x, self.y = position
        self.v_x, self.v_y = velocity
        
    def __str__(self):
        return f"Robot at {self.x}, {self.y} with velocity {self.v_x}, {self.v_y}"
    
    def move(self):
        self.x += self.v_x
        self.y += self.v_y
        self.x %= WIDTH
        self.y %= HEIGHT
        
        
def print_map(robots):
    m = [['.' for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for r in robots:
        m[r.y][r.x] = "#"
    printMatrice(m)
    
    
def print_map_reduced(robots):
    m = [['.' for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for r in robots:
        m[r.y][r.x] = "#"
    if all(c == '#' for c in m[26]):
        
        printMatrice(m)
        input()

def parse():
    
    data : list[str] = getInput.colonneBasique()
    robots = []
    for i, r in enumerate(data):
        r = r.removeprefix("p=")
        position, velocity = r.split(" v=")
        position = tuple(map(int, position.split(",")))
        velocity = tuple(map(int, velocity.split(",")))
        robots.append(Robot(position, velocity))
        
    return robots


def calculate_score(robots):
    nw = sum(1 for r in robots if r.x < WIDTH // 2 and r.y < HEIGHT // 2)
    ne = sum(1 for r in robots if r.x > WIDTH // 2 and r.y < HEIGHT // 2)
    sw = sum(1 for r in robots if r.x < WIDTH // 2 and r.y > HEIGHT // 2)
    se = sum(1 for r in robots if r.x > WIDTH // 2 and r.y > HEIGHT // 2)
    return nw * ne * sw * se

def solve_a():

    robots = parse()
    for r in robots:
        for _ in range(100):
            r.move()
    return calculate_score(robots)

def found(robots):
    m = [['.' for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for r in robots:
        m[r.y][r.x] = "#"
    m = ["".join(row) for row in m]
    if m[26].find("###############################") != -1:
        return True

def solve_b():

    robots = parse()
    for i in range(10000):
        for r in robots:
            r.move()
        if found(robots):
            return i + 1



print("=-=-=-=-= AoC 2024 Day 14 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
