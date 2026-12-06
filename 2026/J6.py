import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import sys
from numpy import argmin, argmax

sys.setrecursionlimit(10000)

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

    def write_dist(self, dists: dict, node, d):
        queue = [(node, 0)]
        dists[node] = d
        i = 0
        while i < len(queue):
            node, d = queue[i]
            for v in self.adjency[node]:
                if not v in dists:
                    dists[v] = d + 1
                    queue.append((v, d+1))
            i += 1


def solve_a():

    data = getInput.matriceDoubleSplit('-', ',')
    convert_str_array_to_int(data)

    g = Graph()
    for line in data:
        src, dests = line
        src = src[0]
        for d in dests:
            g.add_edge(src, d)

    corners = []
    for node in g.adjency:
        if len(g.adjency[node]) == 2:
            corners.append(node)
    dist_corn = [dict() for _ in range(4)]
    for i in range(4):
        g.write_dist(dist_corn[i], corners[i], 0)

    for node in g.adjency:
        if len(set([d[node] for d in dist_corn])) == 1:
            # Same distance to 4 corners = middle
            return node



def solve_b():

    data = getInput.matriceDoubleSplit('-', ',')
    convert_str_array_to_int(data)

    g = Graph()
    for line in data:
        src, dests = line
        src = src[0]
        for d in dests:
            g.add_edge(src, d)

    # Calc distance to corners
    corners = []
    for node in g.adjency:
        if len(g.adjency[node]) == 2:
            corners.append(node)
    dist_corn = [dict() for _ in range(4)]
    for i in range(4):
        g.write_dist(dist_corn[i], corners[i], 0)

    ID_1 = 1
    ID_2 = 2
    ID_3 = 3

    # The light with ID 1 goes at coordinates 47,30.
    # The light with ID 2 goes at coordinates 29,59.
    # The light with ID 3 goes at coordinates 56,35.
    # SO 
    # - 2 is the nearest of corner UP LEFT
    # - DOWN RIGHT is opposite of UP LEFT
    # - DOWN LEFT is nearer from 1 than 3
    # - UP RIGHT is nearer from 3 than 1

    L = 41 # square is 41x41
    upper_left_ix = argmin([dist_corn[i][ID_2] for i in range(4)])
    upper_left = corners[upper_left_ix]

    down_right_ix = argmax([dist_corn[i][upper_left] for i in range(4)])
    down_right = corners[down_right_ix]
    remaining = list(range(4))
    remaining.remove(upper_left_ix)
    remaining.remove(down_right_ix)

    down_left_ix = remaining[argmin([dist_corn[i][ID_1] for i in remaining])]
    down_left = corners[down_left_ix]
    remaining.remove(down_left_ix)

    upper_right_ix = remaining[0]
    upper_right = corners[upper_right_ix]


    # Coords shenagigans
    coords = {ID_1: (47, 30),
              ID_2: (29, 59),
              ID_3: (56, 35)}
    # Compute coords of UPPER LEFT
    dist_2_to_UL = dist_corn[upper_left_ix][ID_2]
    dist_2_to_DL = dist_corn[down_left_ix][ID_2]
    node = ID_2
    x, y = coords[ID_2]
    while len(g.adjency[node]) == 4:
        # Find the left node
        for v in g.adjency[node]:
            dist_UL = dist_corn[upper_left_ix][v]
            dist_DL = dist_corn[down_left_ix][v]
            if dist_UL < dist_2_to_UL and dist_DL < dist_2_to_DL:
                dist_2_to_UL = dist_UL
                dist_2_to_DL = dist_DL
                node = v
                x -= 1
                break
    coords[upper_left] = (x, y + dist_2_to_UL)
    coords[down_left] = (x, y - dist_2_to_DL)

    # Do the same for 2026
    dx = 0
    node = 2026
    dist_2_to_UL = dist_corn[upper_left_ix][node]
    dist_2_to_DL = dist_corn[down_left_ix][node]

    while len(g.adjency[node]) == 4:
            # Find the left node
            for v in g.adjency[node]:
                dist_UL = dist_corn[upper_left_ix][v]
                dist_DL = dist_corn[down_left_ix][v]
                if dist_UL < dist_2_to_UL and dist_DL < dist_2_to_DL:
                    dist_2_to_UL = dist_UL
                    dist_2_to_DL = dist_DL
                    node = v
                    dx += 1
                    break

    coords[2026] = (coords[upper_left][0] + dx, coords[down_left][1] + dist_2_to_DL)
    return f"{coords[2026][0]},{coords[2026][1]}"

print("=-=-=-=-= AoC 2026 Day 6 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
