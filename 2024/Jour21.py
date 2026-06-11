from functools import cache
import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


NUM_KEYPAD = {
    (0, 0): '7',
    (1, 0): '8',
    (2, 0): '9',
    (0, 1): '4',
    (1, 1): '5',
    (2, 1): '6',
    (0, 2): '1',
    (1, 2): '2',
    (2, 2): '3',
    (1, 3): '0',
    (2, 3): 'A'
}
REV_NUM_KEYPAD = {v: k for k, v in NUM_KEYPAD.items()}

DIR_KEYPAD = {
    (1, 0): '^',
    (2, 0): 'A',
    (0, 1): '<',
    (1, 1): 'v',
    (2, 1): '>'
}
REV_DIR_KEYPAD = {v: k for k, v in DIR_KEYPAD.items()}


class Keypad:

    def __init__(self, id, keypad, reverse_keypad):

        self.id = id
        self.keypad = keypad
        self.reverse_keypad = reverse_keypad
        self.prev_keypad = None
        self.memo = {}

    def shortest_paths(self, start, objective) -> list[list]:
        x_cur, y_cur = start
        x_obj, y_obj = objective
        dx = 1 if x_obj - x_cur > 0 else -1
        char_move_x = '>' if dx > 0 else '<'
        dy = 1 if y_obj - y_cur > 0 else -1
        char_move_y = 'v' if dy > 0 else '^'
        possible_paths = []
        move_x_first = []
        move_x_first_valid = True
        while x_cur != x_obj and move_x_first_valid:
            x_cur += dx
            if not (x_cur, y_cur) in self.keypad:
                move_x_first_valid = False
            move_x_first.append(char_move_x)
        while y_cur != y_obj and move_x_first_valid:
            y_cur += dy
            if not (x_cur, y_cur) in self.keypad:
                move_x_first_valid = False
            move_x_first.append(char_move_y)
        x_cur, y_cur = start
        move_y_first = []
        move_y_first_valid = True
        while y_cur != y_obj and move_y_first_valid:
            y_cur += dy
            if not (x_cur, y_cur) in self.keypad:
                move_y_first_valid = False
            move_y_first.append(char_move_y)
        while x_cur != x_obj and move_y_first_valid:
            x_cur += dx
            if not (x_cur, y_cur) in self.keypad:
                move_y_first_valid = False
            move_y_first.append(char_move_x)
        move_x_first.append('A')
        move_y_first.append('A')
        if move_x_first_valid:
            possible_paths.append(move_x_first)
        if move_y_first_valid and move_x_first != move_y_first:
            possible_paths.append(move_y_first)
        return possible_paths

    def number_moves_to(self, start, objective):

        if (start, objective) in self.memo:
            return self.memo[(start, objective)]

        paths = self.shortest_paths(start, objective)
        return_val = float('inf')

        for p in paths:
            return_val = min(return_val, self.prev_keypad.make_moves(p))
        assert return_val != float('inf')

        self.memo[(start, objective)] = return_val
        return return_val

    def make_moves(self, moves):

        # print(self.id * " ", self.id, moves)

        if not self.prev_keypad:
            # Human controlled keypad
            return len(moves)

        # Start from A button
        position = self.reverse_keypad['A']
        number_moves = 0

        for move in moves:
            next_button = self.reverse_keypad[move]
            number_moves += self.number_moves_to(position, next_button)
            position = next_button

        return number_moves


class NumericKeypad(Keypad):

    def __init__(self):
        super().__init__(0, NUM_KEYPAD, REV_NUM_KEYPAD)


class DirectionalKeypad(Keypad):

    def __init__(self, next_keypad):
        super().__init__(next_keypad.id + 1, DIR_KEYPAD, REV_DIR_KEYPAD)
        self.next_keypad = next_keypad
        self.next_keypad.prev_keypad = self


def solve(n_robots):

    passwords = getInput.colonneBasique()
    count = 0
    robots = [NumericKeypad()]

    for i in range(n_robots):
        robots.append(DirectionalKeypad(robots[-1]))

    num_keypad = robots[0]
    for pwd in passwords:
        count += int(pwd[:3]) * (n := num_keypad.make_moves(list(pwd)))

    return count


def solve_a():

    return solve(3)


def solve_b():

    return solve(26)


print("=-=-=-=-= AoC 2024 Day X =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
