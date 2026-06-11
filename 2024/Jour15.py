import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

class Box:
    
    def __init__(self, x, y):
        self.x = x
        self.y = y

DIRECTIONS = [[0, 1], [1, 0], [0, -1], [-1, 0]]
MAP_DIRECTIONS = {
    '>': [1, 0],
    '<': [-1, 0],
    '^': [0, -1],
    'v': [0, 1]
}

def move_box_a(map, x, y, direction):

    if map[y][x] == '#':
        return False
    elif map[y][x] == '.':
        map[y][x] = 'O'
        return True
    else:
        new_x = x + direction[0]
        new_y = y + direction[1]
        if move_box_a(map, new_x, new_y, direction):
            map[y][x] = 'O'
            return True
        else:
            return False
        
def move_box_b(map, x, y, direction, ok_for_move):

    dx, dy = MAP_DIRECTIONS[direction]
    
    def ok_move(x, y, new_x, new_y):
        if not (x, y, new_x, new_y) in ok_for_move:
            ok_for_move.append((x, y, new_x, new_y))
        
    assert map[y][x] == '['

    if direction == '>':
        new_x = x + 1
        new_y = y
        # new_x is right side of the box
        if map[new_y][new_x + 1] == '#':
            return False
        elif map[new_y][new_x + 1] == '.':
            ok_move(x, y, new_x, new_y)
            return True
        elif map[new_y][new_x + 1] == '[':
            if move_box_b(map, new_x + 1, new_y, direction, ok_for_move):
                ok_move(x, y, new_x, new_y)
                return True
            return False
        assert False, f"Should not happen, found {map[new_y][new_x]=}"

    elif direction == '<':
        new_x = x - 1
        new_y = y
        # new_x is free
        if map[new_y][new_x] == '#':
            return False
        elif map[new_y][new_x] == '.':
            ok_move(x, y, new_x, new_y)
            return True
        elif map[new_y][new_x] == ']':
            if move_box_b(map, new_x - 1, new_y, direction, ok_for_move):
                ok_move(x, y, new_x, new_y)
                return True
            return False
        assert False, f"Should not happen, found {map[new_y][new_x]=}"
        
    elif direction == '^' or direction == 'v':
        new_x = x
        new_y = y + dy
        # new_y is free
        if map[new_y][new_x] == '#' or map[new_y][new_x + 1] == '#':
            return False
        elif map[new_y][new_x] == '.' and map[new_y][new_x + 1] == '.':
            ok_move(x, y, new_x, new_y)
            return True
        elif map[new_y][new_x] == ']' and map[new_y][new_x + 1] == '.':
            if move_box_b(map, new_x - 1, new_y, direction, ok_for_move):
                ok_move(x, y, new_x, new_y)
                return True
            return False
        elif map[new_y][new_x] == '.' and map[new_y][new_x + 1] == '[':
            if move_box_b(map, new_x + 1, new_y, direction, ok_for_move):
                ok_move(x, y, new_x, new_y)
                return True
            return False
        elif map[new_y][new_x] == '[':
            if move_box_b(map, new_x, new_y, direction, ok_for_move):
                ok_move(x, y, new_x, new_y)
                return True
            return False
        elif map[new_y][new_x] == ']' and map[new_y][new_x + 1] == '[':
            if move_box_b(map, new_x - 1, new_y, direction, ok_for_move) and move_box_b(map, new_x + 1, new_y, direction, ok_for_move):
                ok_move(x, y, new_x, new_y)
                return True
            return False
        assert False, f"Should not happen, found {map[new_y][new_x]=}"
        
    assert False, f"Should not happen, found {map[new_y][new_x]=}"

def add_direction(x, y, direction):
    
    return (x + direction[0], y + direction[1])
    
def parse_input():

    data = getInput.colonneBasique()
    map = []
    found_line = False
    moves = []
    for line in data:
        if line != '' and not found_line:
            map.append(list(line))
        elif line == '':
            found_line = True
        elif line != '':
            moves.extend(list(line))
            
    return map, moves

def parse_input_b():
    
    data = getInput.colonneBasique()
    map = []
    found_line = False
    moves = []
    for line in data:
        if line != '' and not found_line:
            parsed_line = []
            for c in line:
                if c == '#' or c == '.':
                    parsed_line.append(c)
                    parsed_line.append(c)
                elif c == 'O':
                    parsed_line.append('[')
                    parsed_line.append(']')
                elif c == '@':
                    parsed_line.append('@')
                    parsed_line.append('.')
            map.append(parsed_line)
        elif line == '':
            found_line = True
        elif line != '':
            moves.extend(list(line))

    return map, moves

def calc_score(map, box):
    
    score = 0
    for y in range(len(map)):
        for x in range(len(map[y])):
            if map[y][x] == box:
                score += 100 * y + x
    return score

def solve_a():

    map, moves = parse_input()
    
    # Find lanternfish
    lanternfish = None
    for y in range(len(map)):
        for x in range(len(map[y])):
            if map[y][x] == "@":
                lanternfish = [x, y]
                break
        if lanternfish is not None:
            break
    # printMatrice(map)
        
    for move in moves:
        # print(move)
        # input("Press Enter to continue...")
        direction = MAP_DIRECTIONS[move]
        if move_box_a(map, lanternfish[0] + direction[0], lanternfish[1] + direction[1], direction):
            map[lanternfish[1]][lanternfish[0]] = '.'
            lanternfish = add_direction(lanternfish[0], lanternfish[1], direction)
            map[lanternfish[1]][lanternfish[0]] = '@'
        # printMatrice(map)

    return calc_score(map, 'O')

DEBUG = False

def solve_b():

    map, moves = parse_input_b()
    
    # Find lanternfish
    lanternfish = None
    for y in range(len(map)):
        for x in range(len(map[y])):
            if map[y][x] == "@":
                lanternfish = [x, y]
                break
        if lanternfish is not None:
            break
    if DEBUG: printMatrice(map)

    def move_boxes(ok_boxes):
        for box in ok_boxes:
            x, y, new_x, new_y = box
            map[y][x] = '.'
            map[y][x + 1] = '.'
            map[new_y][new_x] = '['
            map[new_y][new_x + 1] = ']'

    for move in moves:
        if DEBUG: print(move)
        if DEBUG: input("Press Enter to continue...")
        ok_for_move = []
        dx, dy = MAP_DIRECTIONS[move]
        x, y = lanternfish
        new_x = x + dx
        new_y = y + dy
        if map[new_y][new_x] == '.':
            map[y][x] = '.'
            lanternfish = [new_x, new_y]
            map[new_y][new_x] = '@'
        elif map[new_y][new_x] == '[':
            if move_box_b(map, new_x, new_y, move, ok_for_move):
                move_boxes(ok_for_move)
                map[y][x] = '.'
                lanternfish = [new_x, new_y]
                map[new_y][new_x] = '@'
        elif map[new_y][new_x] == ']':
            if move_box_b(map, new_x - 1, new_y, move, ok_for_move):
                move_boxes(ok_for_move)
                map[y][x] = '.'
                lanternfish = [new_x, new_y]
                map[new_y][new_x] = '@'
        if DEBUG: printMatrice(map)
        
    return calc_score(map, '[')


print("=-=-=-=-= AoC 2024 Day 15 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
