import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from collections import deque

data = getInput.matriceDoubleSplit('~', ',')
convert_str_array_to_int(data)

X, Y, Z = 0, 1, 2
HEIGHTS_TOP = {}
HEIGHTS_BOTTOM = {}


def intersection(corner1_1, corner1_2, corner2_1, corner2_2):
    if corner1_1[X] > corner2_2[X] or corner1_2[X] < corner2_1[X]:
        return False
    if corner1_1[Y] > corner2_2[Y] or corner1_2[Y] < corner2_1[Y]:
        return False
    return True


class Brick:

    def __init__(self, pos1, pos2) -> None:
        self.pos1 = pos1
        self.pos2 = pos2
        self.finished = False
        self.ajouter_height()

    def ajouter_height(self):
        if not self.pos2[Z] in HEIGHTS_TOP:
            HEIGHTS_TOP[self.pos2[Z]] = []
        HEIGHTS_TOP[self.pos2[Z]].append(self)
        if not self.pos1[Z] in HEIGHTS_BOTTOM:
            HEIGHTS_BOTTOM[self.pos1[Z]] = []
        HEIGHTS_BOTTOM[self.pos1[Z]].append(self)

    def enlever_height(self):
        HEIGHTS_TOP[self.pos2[Z]].remove(self)
        if len(HEIGHTS_TOP[self.pos2[Z]]) == 0:
            del HEIGHTS_TOP[self.pos2[Z]]
        HEIGHTS_BOTTOM[self.pos1[Z]].remove(self)
        if len(HEIGHTS_BOTTOM[self.pos1[Z]]) == 0:
            del HEIGHTS_BOTTOM[self.pos1[Z]]

    def __repr__(self) -> str:
        return f"Brick({self.pos1}, {self.pos2})"

    def getTop(self):
        return self.pos2[Z]

    def getBottom(self):
        return self.pos1[Z]

    def fall(self):
        if self.cannot_fall():
            self.finished = True
            return True
        self.enlever_height()
        self.pos1[Z] -= 1
        self.pos2[Z] -= 1
        self.ajouter_height()
        self.finished = False
        return False

    def cannot_fall(self):
        if self.pos1[Z] <= 1:
            return True
        if self.pos1[Z] - 1 in HEIGHTS_TOP:
            for brick in HEIGHTS_TOP[self.pos1[Z] - 1]:
                if self.collide(brick):
                    return True
        return False

    def collide(self, other):
        top_self = self.getTop()
        top_other = other.getTop()
        bottom_self = self.getBottom()
        bottom_other = other.getBottom()
        if top_self == bottom_other - 1:
            return intersection(self.pos1, self.pos2, other.pos1, other.pos2)
        elif top_other == bottom_self - 1:
            return intersection(self.pos1, self.pos2, other.pos1, other.pos2)


class Graph():

    def __init__(self):
        self.adjency = {}

    def add_edge(self, node1, node2):
        if node1 not in self.adjency:
            self.adjency[node1] = []
        self.adjency[node1].append(node2)

    def exists_edge(self, node1, node2):
        if node1 not in self.adjency:
            return False
        return node2 in self.adjency[node1]

    def dfs(self, start, visited):
        count = 0
        stack = deque()
        stack.append(start)
        while len(stack) > 0:
            node = stack.pop()
            if node in visited:
                continue
            count += 1
            visited.add(node)
            if node in self.adjency:
                for neighbour in self.adjency[node]:
                    stack.append(neighbour)
        return count


briques = {Brick(*b): False for b in data}
while not all(b.finished for b in briques):
    for b in briques:
        b.fall()


def solve_a():
    solution = 0
    for b in briques:
        # On regarde si en enlevant la brique, on peut faire tomber les autres
        b.enlever_height()
        valid = True
        if b.getTop() + 1 in HEIGHTS_BOTTOM:
            for brick in HEIGHTS_BOTTOM[b.getTop() + 1]:
                if not brick.cannot_fall():
                    valid = False
                    break
        if valid:
            solution += 1
        b.ajouter_height()
    return solution


def solve_b():
    g = Graph()
    N = len(briques)
    solution = 0
    for b in briques:
        t = b.getTop()
        if t + 1 in HEIGHTS_BOTTOM:
            for brick in HEIGHTS_BOTTOM[t + 1]:
                if b.collide(brick):
                    g.add_edge(b, brick)
    root = (0, 0, 0)
    for b in HEIGHTS_BOTTOM[1]:
        g.add_edge(root, b)
    for b in briques:
        res = N - g.dfs(root, set([b]))
        solution += res
    return solution



print("=-=-=-=-= AoC 2023 Day 22 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
