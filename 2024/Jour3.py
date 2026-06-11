import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from re import findall

def execute_instruction(instruction: str):
    instruction = instruction[4:-1]
    a, b = map(int, instruction.split(","))
    return a * b


def solve_a():

    def calculate_mult(line: str):
        instructions = findall(r"mul\(\d?\d?\d?,\d?\d?\d?\)", line)
        return sum(execute_instruction(instruction) for instruction in instructions)

    data = getInput.colonneBasique()
    return sum(calculate_mult(line) for line in data)

enabled = True

def solve_b():
        
    def calculate_mult(line: str):
        global enabled
        sum = 0
        instructions = findall(r"(mul\(\d?\d?\d?,\d?\d?\d?\))|(do\(\))|(don't\(\))", line)
        for instruction in instructions:
            if instruction[0]:
                if enabled:
                    sum += execute_instruction(instruction[0])
            elif instruction[1]:
                enabled = True
            elif instruction[2]:
                enabled = False
        return sum

    return sum(calculate_mult(line) for line in getInput.colonneBasique())

print("=-=-=-=-= AoC 2023 Day 1 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())