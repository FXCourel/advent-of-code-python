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
        parents = {}
        queue = Heap()
        queue.add(HeapNode(start, 0, None))
        while len(queue.heap) > 0:
            heapnode = queue.remove_min()
            d, node = heapnode.dist, heapnode.node
            # print(node, d)
            if node == ends:
                parents[node] = heapnode.prev
                path = [node]
                while node != start:
                    node = parents[node]
                    path.append(node)
                path.reverse()
                return d, path
            if (not node in distances):
                distances[node] = d
                parents[node] = heapnode.prev
                try:
                    for neighbour, dist in self.adjency[node]:
                        queue.add(HeapNode(neighbour, d + dist, node))
                except:
                    pass

def parse_a():

    data = getInput.matriceBasique(',')
    convert_str_array_to_int(data)
    return data


WIDTH = 70 + 1
HEIGHT = 70 + 1
STEPS = 1024


def solve_a():

    data = parse_a()
    g = Graph()
    map = [['#' if [x, y] in data[:STEPS] else '.' for x in range(WIDTH)] for y in range(HEIGHT)]
    for y in range(HEIGHT):
        for x in range(WIDTH):
            if [x, y] in data[:STEPS]:
                continue
            for d in DIRECTIONS:
                nx, ny = x + d[0], y + d[1]
                if nx < 0 or ny < 0 or nx >= WIDTH or ny >= HEIGHT or [nx, ny] in data[:STEPS]:
                    continue
                g.add_edge((x, y), (nx, ny), 1)
                # print((x, y), (nx, ny))
    return g.shortest_path((0, 0), (WIDTH-1, HEIGHT-1))[0]


def solve_b():

    data = parse_a()
    g = Graph()
    begin = STEPS
    map = [['#' if [x, y] in data[:begin] else '.' for x in range(WIDTH)] for y in range(HEIGHT)]
    for y in range(HEIGHT):
            for x in range(WIDTH):
                if [x, y] in data[:begin]:
                    continue
                for d in DIRECTIONS:
                    nx, ny = x + d[0], y + d[1]
                    if nx < 0 or ny < 0 or nx >= WIDTH or ny >= HEIGHT or [nx, ny] in data[:begin]:
                        continue
                    g.add_edge((x, y), (nx, ny), 1)
    _, path = g.shortest_path((0, 0), (WIDTH-1, HEIGHT-1))
    for n_fallen in range(begin, len(data)):
        x, y = data[n_fallen]
        map[y][x] = '#'
        # print(n_fallen, data[n_fallen])
        # printMatrice(map)
        for d in DIRECTIONS:
            nx, ny = x + d[0], y + d[1]
            if (nx, ny) in g.adjency:
                l: list = g.adjency[(nx, ny)]
                l.remove(((x, y), 1))
                    # print((x, y), (nx, ny))
        if (x, y) in path:
            try:
                _, path = g.shortest_path((0, 0), (WIDTH-1, HEIGHT-1))
            except:
                return data[n_fallen]


print("=-=-=-=-= AoC 2024 Day 18 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
