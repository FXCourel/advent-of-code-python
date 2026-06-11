import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

import graphviz


class Graph():

    def __init__(self):
        self.adjency = {}
        self.reverse_adjency = {}

    def add_edge(self, node1, node2):
        if node1 not in self.adjency:
            self.adjency[node1] = set()
        self.adjency[node1].add(node2)
        if node2 not in self.reverse_adjency:
            self.reverse_adjency[node2] = set()
        self.reverse_adjency[node2].add(node1)

    def exists_edge(self, node1, node2):
        if node1 not in self.adjency:
            return False
        return node2 in self.adjency[node1]
    
    def find_3_cliques(self):
        set_3_cliques = []
        for node in self.adjency:
            for neighbor1 in self.adjency[node]:
                for neighbor2 in self.adjency[neighbor1]:
                    if neighbor2 in self.adjency[node]:
                        s = set([node, neighbor1, neighbor2])
                        if s not in set_3_cliques:
                            set_3_cliques.append(s)
        return set_3_cliques
    
    def dfs(self, start):
        visited = set()
        stack = [start]
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            stack.extend(neighbor for neighbor in self.adjency.get(node, []) if neighbor not in visited)
        return visited
    
    def find_biggest_clique(self):
        biggest_clique = None
        
        def bron_kerbosch(r, p, x):
            nonlocal biggest_clique
            if not p and not x:
                if biggest_clique is None or len(r) > len(biggest_clique):
                    biggest_clique = r.copy()
                return
            for node in p.copy():
                r.add(node)
                bron_kerbosch(r | {node}, p & self.adjency[node], x & self.adjency[node])
                r.remove(node)
                p.remove(node)
                x.add(node)
        
        bron_kerbosch(set(), set(self.adjency.keys()), set())
        
        return biggest_clique

def parse_input():
    
    data = getInput.colonneBasique()
    g = Graph()
    for line in data:
        node1, node2 = line.split('-')
        g.add_edge(node1, node2)
        g.add_edge(node2, node1)
    return g

def has_t_computer(clique):
    return any(node.startswith('t') for node in clique)


def solve_a():

    graph = parse_input()
    return sum(1 for clique in graph.find_3_cliques() if has_t_computer(clique))


def solve_b():

    graph = parse_input()
    return ",".join(sorted(list(graph.find_biggest_clique())))


print("=-=-=-=-= AoC 2024 Day 23 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
