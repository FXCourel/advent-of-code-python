import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import math

def S(n):
    return (n*(n+1))//2

def resolve(seed, pos):
    if pos < len(seed):
        return seed[pos]
    step_added = (math.isqrt(1 + 8 * (pos - len(seed))) - 1) // 2
    start_of_successors = S(step_added) + len(seed)
    copy_index = pos - start_of_successors
    # span during turn n is n..2n included
    start_copy = step_added
    end_copy = 2 * start_copy
    return resolve(seed, end_copy - copy_index)

def parse_input():
    data: list[str] = getInput.colonneBasique()
    seed = data[0].removeprefix('Seed: ')
    pwd_start = int(data[1].removeprefix('Password start: '))
    pwd_end = int(data[2].removeprefix('Password length: '))
    return seed, pwd_start, pwd_end

def solve_a():

    seed, pwd_start, pwd_len = parse_input()
    return "".join(resolve(seed, pwd_start - 1 + i) for i in range(pwd_len))

def solve_b():

    seed, pwd_start, pwd_len = parse_input()
    return "".join(resolve(seed, 100000000000000 + pwd_start - 1 + i) for i in range(pwd_len))


print("=-=-=-=-= AoC 2026 Day 7 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
