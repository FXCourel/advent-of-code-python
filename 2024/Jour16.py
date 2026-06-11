import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


class HeapNode():

    def __init__(self, node, dist, prev) -> None:
        self.node = node
        self.prev = prev
        self.dist = dist

    def __lt__(self, other):
        return self.dist < other.dist

    def __gt__(self, other):
        return self.dist > other.dist


class Heap():

    def __init__(self) -> None:
        self.heap = []
        self.size = 0

    def percoler_up(self, i):
        while i > 0:
            parent = (i-1)//2
            if self.heap[i] < self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def percoler_down(self, i):
        while i < self.size:
            left = 2*i + 1
            right = 2*i + 2
            if right < self.size and self.heap[right] < self.heap[left] and self.heap[right] < self.heap[i]:
                self.heap[right], self.heap[i] = self.heap[i], self.heap[right]
                i = right
            elif left < self.size and self.heap[left] < self.heap[i]:
                self.heap[left], self.heap[i] = self.heap[i], self.heap[left]
                i = left
            else:
                break

    def add(self, element):
        self.heap.append(element)
        self.percoler_up(self.size)
        self.size += 1

    def est_tas(self):
        for i in range(self.size//2):
            if self.heap[i] > self.heap[2*i+1]:
                return False
            if 2*i+2 < self.size and self.heap[i] > self.heap[2*i+2]:
                return False
        return True

    def get_min(self):
        return self.heap[0]

    def remove_min(self):
        get = self.heap[0]
        self.heap[0] = self.heap[self.size-1]
        self.size -= 1
        self.heap.pop()
        self.percoler_down(0)
        return get


class Graph():

    def __init__(self):
        self.adjency = {}
        self.reverse_adjency = {}

    def add_edge(self, node1, node2, dist):
        if node1 not in self.adjency:
            self.adjency[node1] = []
        self.adjency[node1].append((node2, dist))
        if node2 not in self.reverse_adjency:
            self.reverse_adjency[node2] = []
        self.reverse_adjency[node2].append((node1, dist))

    def exists_edge(self, node1, node2):
        if node1 not in self.adjency:
            return False
        return node2 in self.adjency[node1]

    def shortest_path(self, start, ends):

        distances = {}
        queue = Heap()
        queue.add(HeapNode(start, 0, None))
        while len(queue.heap) > 0:
            heapnode = queue.remove_min()
            d, node = heapnode.dist, heapnode.node
            # print(node, d)
            if node in ends:
                return d
            if (not node in distances):
                distances[node] = d
                try:
                    for neighbour, dist in self.adjency[node]:
                        queue.add(HeapNode(neighbour, d + dist, node))
                except:
                    pass

    def shortest_paths(self, start, ends):

        distances = {}
        parents = {}
        
        def add_parent(node, parent):
            if node in parents:
                return
            parents[node] = parent

        queue = Heap()
        queue.add(HeapNode(start, 0, None))
        while len(queue.heap) > 0:
            heapnode = queue.remove_min()
            d, node = heapnode.dist, heapnode.node
            # print(node, d, heapnode.prev)
            if node in ends:
                parents[node] = [heapnode.prev]
                return parents, node
            elif (not node in distances):
                parents[node] = [heapnode.prev]
                distances[node] = d
                try:
                    for neighbour, dist in self.adjency[node]:
                        queue.add(HeapNode(neighbour, d + dist, node))
                except:
                    pass
            elif node in distances and d == distances[node]:
                parents[node].append(heapnode.prev)


SCORE_TURN = 1000
SCORE_MOVE = 1


def parse_a():

    data = getInput.tableauDoubleEntree()
    S, E = None, None
    width, height = len(data[0]), len(data)
    g = Graph()
    for y in range(height):
        for x in range(width):
            if data[y][x] != "#":
                nodes = [(x, y, d) for d in DIRECTIONS]
                g.add_edge(nodes[0], nodes[1], SCORE_TURN)
                g.add_edge(nodes[1], nodes[2], SCORE_TURN)
                g.add_edge(nodes[2], nodes[3], SCORE_TURN)
                g.add_edge(nodes[3], nodes[0], SCORE_TURN)
                g.add_edge(nodes[0], nodes[3], SCORE_TURN)
                g.add_edge(nodes[3], nodes[2], SCORE_TURN)
                g.add_edge(nodes[2], nodes[1], SCORE_TURN)
                g.add_edge(nodes[1], nodes[0], SCORE_TURN)
                for i, (dx, dy) in enumerate(DIRECTIONS):
                    nx, ny = x + dx, y + dy
                    if nx >= 0 and nx < width and ny >= 0 and ny < height and data[ny][nx] != "#":
                        g.add_edge(
                            (x, y, DIRECTIONS[i]), (nx, ny, DIRECTIONS[i]), SCORE_MOVE)
            if data[y][x] == "S":
                S = (x, y, DIRECTIONS[1])
            if data[y][x] == "E":
                E = [(x, y, d) for d in DIRECTIONS]

    print(data)
    return g, S, E


def solve_a():

    g, S, E = parse_a()
    return g.shortest_path(S, E)


def solve_b():

    g, S, E = parse_a()
    parents, final_node = g.shortest_paths(S, E)
    visited = set()
    queue = [final_node]
    while len(queue) > 0:
        node = queue.pop()
        print(f"Node: {node}")
        if node is None:
            continue
        x, y, _ = node
        visited.add((x, y))
        try:
            queue.extend(parents[node])
        except:
            pass
    return len(visited)


print("=-=-=-=-= AoC 2024 Day X =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
