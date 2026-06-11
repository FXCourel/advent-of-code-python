import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
from collections import deque


def solve_a():

    data = getInput.matriceDoubleSplit(": ", " ")

    g = {}
    for line in data:
        a = line[0][0]
        for b in line[1]:
            if a not in g:
                g[a] = []
            g[a].append(b)
    
    # dfs
    def dfs(start, end):
        started = deque()
        started.append(start)
        s = 0
        path = []
        while started:
            current = started.pop()
            if current == end:
                s += 1
                continue
            path.append(current)
            for neigh in g.get(current, []):
                if neigh not in path:
                    started.append(neigh)
            path.pop()

        return s
    
    return dfs("you", "out")


def solve_b():

    data = getInput.matriceDoubleSplit(": ", " ")

    g = {}
    for line in data:
        a = line[0][0]
        for b in line[1]:
            if a not in g:
                g[a] = []
            g[a].append(b)
    
    # dfs
    memo = {}
    def dfs(node, end, path, got_fft=False, got_dac=False):

        if node == end:
            return 1 if got_fft and got_dac else 0
        if (node, got_fft, got_dac) in memo:
            return memo[(node, got_fft, got_dac)]
        s = 0
        path.append(node)
        for neigh in g.get(node, []):
            if neigh not in path:
                s += dfs(neigh, end, path, got_fft or node == "fft", got_dac or node == "dac")
        path.pop()
        memo[(node, got_fft, got_dac)] = s
        return s
    
    return dfs("svr", "out", [])


print("=-=-=-=-= AoC 2025 Day 11 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
