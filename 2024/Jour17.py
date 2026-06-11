import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

def parse_input():
    
    data :list[str] = getInput.colonneBasique()
    registers = {}
    for line in data:
        if line.startswith("Register"):
            line = line.removeprefix("Register ")
            id, number = line.split(": ")
            registers[id] = int(number)
        elif line.startswith("Program"):
            line = line.removeprefix("Program: ")
            return registers, list(map(int, line.split(",")))

def combo_operand(registers, operand):
    if 0 <= operand <= 3:
        return operand
    elif operand == 4:
        return registers['A']
    elif operand == 5:
        return registers['B']
    elif operand == 6:
        return registers['C']
    elif operand == 7:
        raise ValueError("Invalid operand")

def execute_program(registers, opcode, litteral_op):
    
    return_value = {
        'pointer': lambda ptr: ptr + 2,
        'output': None
    }
    
    if opcode == 0: # adv
        combo_op = combo_operand(registers, litteral_op)
        registers['A'] //= 2 ** combo_op
    elif opcode == 1: # bxl
        registers['B'] ^= litteral_op
    elif opcode == 2: # bnd
        combo_op = combo_operand(registers, litteral_op)
        registers['B'] = combo_op % 8
    elif opcode == 3: # jnz
        if registers['A'] != 0:
            return_value['pointer'] = lambda _: litteral_op
    elif opcode == 4: # bxc
        registers['B'] ^= registers['C']
    elif opcode == 5: # out
        combo_op = combo_operand(registers, litteral_op)
        return_value['output'] = combo_op % 8
    elif opcode == 6: # bdv
        combo_op = combo_operand(registers, litteral_op)
        registers['B'] = registers['A'] // (2 ** combo_op)
    elif opcode == 7: # cdv
        combo_op = combo_operand(registers, litteral_op)
        registers['C'] = registers['A'] // (2 ** combo_op)
    return return_value

def execute_program_hardcode(A):
    
    B = 0
    C = 0
    output = []
    while A > 0:
        B = A % 8
        B ^= 2
        C = A // (2 ** B)
        B ^= C
        A //= 8
        B ^= 7
        output.append(B % 8)
    return output


def reverse(program_target):
    
    target = program_target.copy()
    
    a_possibilities = [0]
    new_a_possibilities = []
    program_target = reversed(program_target)
    for n in program_target:
        for A in a_possibilities:
            # n got from B % 8
            A *= 8
            for a in range(8):
                mod = a
                a += A
                b = a % 8
                b ^= 2
                c = a // (2**b)
                b ^= c
                b ^= 7
                if b % 8 == n:
                    A += mod
                    # print(n, "ok", a)
                    new_a_possibilities.append(A)
                    A -= mod
        a_possibilities = new_a_possibilities
        new_a_possibilities = []
    print("Target", target)
    a_possibilities.sort()
    for A in a_possibilities:
        if execute_program_hardcode(A) == target:
            print("Found", A)
        print(A)
        print(execute_program_hardcode(A))

def solve_a():

    registers, program = parse_input()
    # return execute_program_hardcode(registers['A'])
    pointer = 0
    output = []
    while True:
        try:
            opcode, litteral_op = program[pointer], program[pointer + 1]
            print(registers, opcode, litteral_op)
            return_value = execute_program(registers, opcode, litteral_op)
            pointer = return_value['pointer'](pointer)
            print(return_value['output'])
            if return_value['output'] is not None:
                output.append(return_value['output'])
        except IndexError:
            break
    return ",".join(map(str, output))


def solve_b():

    registers, program = parse_input()
    return reverse(program)
    A_initial = 282743586241551
    good_output = 0
    found = False
    while True:
        registers['A'] = A_initial
        registers['B'] = 0
        registers['C'] = 0
        pointer = 0
        output = []
        if A_initial % 100_000 == 0:
            print(A_initial)
        while True:
            try:
                opcode, litteral_op = program[pointer], program[pointer + 1]
                return_value = execute_program(registers, opcode, litteral_op)
                pointer = return_value['pointer'](pointer)
                if return_value['output'] is not None:
                    output.append(return_value['output'])
                    if len(output) > len(program) or output[-1] != program[len(output) - 1]:
                        break
            except IndexError:
                break
            # print(A_initial, output)
        if output[:14] == [2, 4, 1, 2, 7, 5, 4, 3, 0, 3, 1, 7, 5, 5] and (not found or len(output) > 15):
            print(A_initial, output, A_initial - good_output)
            good_output = A_initial
        if output == program:
            return A_initial
        A_initial += 524288



print("=-=-=-=-= AoC 2024 Day 17 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
