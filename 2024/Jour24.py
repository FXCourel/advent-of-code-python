import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
import re
import graphviz


def get_var(exprs, values, var):
    if var in values:
        return values[var]
    expr = exprs[var]
    if e := re.fullmatch(r"(\w+) AND (\w+)", expr):
        a, b = e.groups()
        a = get_var(exprs, values, a)
        b = get_var(exprs, values, b)
        values[var] = a & b
    elif e := re.fullmatch(r"(\w+) OR (\w+)", expr):
        a, b = e.groups()
        a = get_var(exprs, values, a)
        b = get_var(exprs, values, b)
        values[var] = a | b
    elif e := re.fullmatch(r"(\w+) XOR (\w+)", expr):
        a, b = e.groups()
        a = get_var(exprs, values, a)
        b = get_var(exprs, values, b)
        values[var] = a ^ b
    else:
        assert False, f"Unknown expression: {expr}"
    return values[var]


def parse_input():

    data = getInput.colonneBasique()
    exprs = {}
    values = {}
    z_vars = []
    for line in data:
        if e := re.fullmatch(r"(.+) -> (\w+)", line):
            expr, var = e.groups()
            exprs[var] = expr
        elif e := re.fullmatch(r"(\w+): (\d)", line):
            var, val = e.groups()
            values[var] = int(val)
    return exprs, values


def bin_to_int(exprs, values, start):
    i = 0
    ans = 0
    while True:
        if f"{start}{i:02}" not in exprs and f"{start}{i:02}" not in values:
            return ans
        else:
            ans += get_var(exprs, values, f"{start}{i:02}") << i
            i += 1


def solve_a():

    exprs, values = parse_input()
    return bin_to_int(exprs, values, 'z')

def swap(exprs, a, b):
    exprs[a], exprs[b] = exprs[b], exprs[a]

def solve_b():
    
    exprs, values_init = parse_input()
    values = values_init.copy()

    swaps = [
        ('z12', 'jpj'),
        ('z26', 'kgj'),
        ('z07', 'rts'),
        ('chv', 'vvw'),
    ]
    
    for a, b in swaps:
        swap(exprs, a, b)

    g = graphviz.Digraph()
    for var in values_init:
        g.node(var)
    for var in exprs:
        g.node(var)
    i = 0
    for (output, expr) in exprs.items():
        a, op, b = expr.split(" ")
        op_id = op + f"-{i}"
        i += 1
        g.node(op_id, label=op)
        g.edge(a, op_id)
        g.edge(b, op_id)
        g.edge(op_id, output)
    # g.render(format='pdf', filename='graph', view=True)

    return ",".join(sorted([a for swap in swaps for a in swap]))

    # Must be swapped: z26, z12
print("=-=-=-=-= AoC 2024 Day 24 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
