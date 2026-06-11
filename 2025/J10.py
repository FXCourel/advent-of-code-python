from functools import lru_cache
import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
from re import *
from collections import deque
from z3 import *


def solve_a():

    data = getInput.matriceBasique(" ")
    print(data)

    def min_presses(state, changes):
        visited = set()
        queue = deque()
        initial = (tuple(state), 0)
        queue.append(initial)
        visited.add(initial[0])
        while queue:
            current_state, presses = queue.popleft()
            if all(current_state):
                return presses
            for change in changes:
                new_state = list(current_state)
                for idx in change:
                    new_state[idx] = not new_state[idx]
                new_state_tuple = tuple(new_state)
                if new_state_tuple not in visited:
                    visited.add(new_state_tuple)
                    queue.append((new_state_tuple, presses + 1))

    s = 0
    for line in data:
        state = line[0]
        state = [c == "." for c in state[1:-1]]
        changes = [list(map(int, c[1:-1].split(","))) for c in line[1:-1]]
        # print(changes, state)
        s += min_presses(state, changes)
    return s



def solve_b():

    data = getInput.matriceBasique(" ")
    print(data)

    @lru_cache
    def min_presses(objective, changes):
        # Use z3 solver
        s = Optimize()
        n = len(changes)
        presses = [Int(f'p{i}') for i in range(n)]
        eq = []
        for i, e in enumerate(objective):
            terms = []
            for j in range(n):
                if i in changes[j]:
                    terms.append(presses[j])
            eq.append(Sum(terms) == e)
        s.minimize(Sum(presses))
        for e in eq:
            s.add(e)
        for p in presses:
            s.add(p >= 0)
        if s.check() == sat:
            m = s.model()
            total_presses = sum(m[p].as_long() for p in presses)
            return total_presses



    s = 0
    for i, line in enumerate(data):
        objective = tuple(map(int, line[-1][1:-1].split(",")))
        changes = [list(map(int, c[1:-1].split(","))) for c in line[1:-1]]
        changes_t = tuple(tuple(c) for c in changes)
        print(i, changes, objective)
        s += min_presses(objective, changes_t)
    return s


print("=-=-=-=-= AoC 2025 Day X =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
