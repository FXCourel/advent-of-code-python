from collections import defaultdict, deque
import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

MODULO = 16777216


def solve_a():

    def next_secret(secret):
        for _ in range(2000):
            step_1 = ((secret << 6) ^ secret) % MODULO
            step_2 = ((step_1 >> 5) ^ step_1) % MODULO
            step_3 = ((step_2 << 11) ^ step_2) % MODULO
            secret = step_3
        return step_3

    data = getInput.colonneBasique()
    convert_str_array_to_int(data)
    return sum(next_secret(secret) for secret in data)


def solve_b():

    data = getInput.colonneBasique()
    convert_str_array_to_int(data)
    
    sequence_to_bananas = defaultdict(int)
    
    def next_secret(secret):
        seq = deque()
        last_digit = secret % 10
        seen = set()
        for _ in range(2000):
            step_1 = ((secret << 6) ^ secret) % MODULO
            step_2 = ((step_1 >> 5) ^ step_1) % MODULO
            step_3 = ((step_2 << 11) ^ step_2) % MODULO
            secret = step_3
            new_last_digit = secret % 10
            seq.append(new_last_digit - last_digit)
            last_digit = new_last_digit
            if len(seq) > 4:
                seq.popleft()
            if len(seq) == 4 and (t := tuple(seq)) not in seen:
                sequence_to_bananas[t] += last_digit
                seen.add(t)
                
    for secret in data:
        next_secret(secret)
        
    return max(sequence_to_bananas.values())

print("=-=-=-=-= AoC 2024 Day 22 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
