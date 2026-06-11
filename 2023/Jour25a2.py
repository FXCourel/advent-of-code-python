from typing import Any
import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from collections import deque
from queue import PriorityQueue
from Modules.map import *
from itertools import combinations
import numpy as np
import graphviz

data = getInput.matriceDoubleSplit(': ', ' ')
print(data)

class Graph():

    def __init__(self):
        self.adjency = {}

    def add_edge(self, node1, node2):
        if node1 not in self.adjency:
            self.adjency[node1] = []
        self.adjency[node1].append(node2)
        if node2 not in self.adjency:
            self.adjency[node2] = []
        self.adjency[node2].append(node1)

    def exists_edge(self, node1, node2):
        if node1 not in self.adjency:
            return False
        return node2 in self.adjency[node1]
    
    def count_connexe(self, node):
        visited = set()
        to_visit = deque()
        to_visit.append(node)
        while len(to_visit) > 0:
            current = to_visit.pop()
            if current in visited:
                continue
            visited.add(current)
            if current not in self.adjency:
                continue
            for neighbour in self.adjency[current]:
                to_visit.append(neighbour)
        return len(visited)

g = Graph()
remove = [('mtl', 'pgl'), ('zkv', 'zxb'), ('scf', 'lkf')]
for source, dest in data:
    for d in dest:
        s = source[0]
        if (d, s) in remove or (s, d) in remove:
            continue
        else:
            g.add_edge(s, d)
a = g.count_connexe('mtl')
b = g.count_connexe('pgl')
print(a, b, a*b)