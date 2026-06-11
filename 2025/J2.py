import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.ligneUnique(',')
    sum = 0
    for string in data:
        low, high = string.split('-')
        low_num, high_num = int(low), int(high)
        print(low, high)
        a, b = len(low), len(high)
        if a == b and a % 2 == 1:
            continue
        elif a == b-1 or a == b:
            c = a if a % 2 == 0 else b
            # Generate palindromes of length c
            half_len = c // 2
            for i in range(10**(half_len-1), 10**half_len):
                n = i + i * 10**(half_len)
                if low_num <= n <= high_num:
                    sum += n
        else:
            raise ValueError()
    return sum



def solve_b():

    data = getInput.ligneUnique(',')
    sum = 0
    for string in data:
        found = set()
        low, high = string.split('-')
        low_num, high_num = int(low), int(high)
        print(low, high)
        a, b = len(low), len(high)
        for div in range(1, a//2 + 1):
            if a % div != 0:
                continue
            print(div)
            cut_len = div
            for i in range(10**(cut_len-1), 10**cut_len):
                n = int(str(i) * (a // div))
                if low_num <= n <= high_num and n not in found:
                    print(div, "Found", n)
                    sum += n
                    found.add(n)
        if a != b:
            for div in range(1, b//2 + 1):
                if b % div != 0:
                    continue
                print(div)
                cut_len = div
                for i in range(10**(cut_len-1), 10**cut_len):
                    n = int(str(i) * (b // div))
                    if low_num <= n <= high_num and n not in found:
                        print(div, "Found", n)
                        sum += n
                        found.add(n)
    return sum


print("=-=-=-=-= AoC 2025 Day 2 =-=-=-=-=")
# print("Part 1:", solve_a())
print("Part 2:", solve_b())
