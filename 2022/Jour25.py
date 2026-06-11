import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


SNAFU_DEC_CHAR = {
    '2': 2,
    '1': 1,
    '0': 0,
    '-': -1,
    '=': -2,
}
DEC_SNAFU_CHAR = {v: k for k, v in SNAFU_DEC_CHAR.items()}

BASE = 5


def SNAFU_to_dec(snafu: str):

    result = 0
    power = 1
    snafu = reversed(snafu)
    for c in snafu:
        result += power * SNAFU_DEC_CHAR[c]
        power *= BASE
    return result

def dec_to_SNAFU(dec: int):
    
    retenue = 0
    snafu = ""
    while dec > 0:
        mod = dec % BASE
        mod += retenue
        retenue = 0
        if mod > 2:
            mod -= BASE
            retenue += 1
        elif mod < -2:
            mod += BASE
            retenue -= 1
        snafu += DEC_SNAFU_CHAR[mod]
        dec //= BASE
    return "".join(reversed(snafu))

def solve_a():

    data = getInput.colonneBasique()
    return (dec := sum(SNAFU_to_dec(snafu) for snafu in data)), dec_to_SNAFU(dec)


def solve_b():

    return


print("=-=-=-=-= AoC 2022 Day 25 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
