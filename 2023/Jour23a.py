import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from collections import deque
from queue import PriorityQueue
from Modules.map import *

data = getInput.tableauDoubleEntree()
printMatrice(data)

class HeapNode():

    def __init__(self, node, dist) -> None:
        self.node = node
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
    
    def shortest_path(self, start):
        
        distances = {}
        queue = Heap()
        queue.add(HeapNode(start, 0))
        while len(queue.heap) > 0:
            heapnode = queue.remove_min()
            d, node = heapnode.dist, heapnode.node
            print(d, node)
            if (not node in distances) or d < distances[node]:
                distances[node] = d
                try:
                    for neighbour, dist in self.adjency[node]:
                        print(neighbour, dist)
                        queue.add(HeapNode(neighbour, d-dist))
                except:
                    pass
        return distances
    
    def topological_sort(self):
        # Return a list of nodes in topological order
        order = []
        visited = set()
        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            try:
                for neighbour in self.reverse_adjency[node]:
                    dfs(neighbour)
            except KeyError:
                pass
            order.append(node)
        for node, _ in self.reverse_adjency:
            dfs(node)
        return order
    
g = Graph()
X = len(data[0])
Y = len(data)

arrow = ['>', '<', '^', 'v']
    

START = (1, 0)
END = (X-2, Y-1)
intersections = [START, END]
# Build nodes
for x in range(X):
    for y in range(Y):
        # if data[y][x] == '.':
        #     if x > 0 and data[y][x-1] != '#':
        #         g.add_edge((x,y), (x-1,y))
        #     if x < X-1 and data[y][x+1] != '#':
        #         g.add_edge((x,y), (x+1,y))
        #     if y > 0 and data[y-1][x] != '#':
        #         g.add_edge((x,y), (x,y-1))
        #     if y < Y-1 and data[y+1][x] != '#':
        #         g.add_edge((x,y), (x,y+1))
        # elif data[y][x] == '>':
        #     g.add_edge((x,y), (x+1,y))
        # elif data[y][x] == '<':
        #     g.add_edge((x,y), (x-1,y))
        # elif data[y][x] == 'v':
        #     g.add_edge((x,y), (x,y+1))
        # elif data[y][x] == '^':
        #     g.add_edge((x,y), (x,y-1))
        if data[y][x] == '.':
            c = 0
            if x > 0 and data[y][x-1] in arrow:
                c += 1
            if x < X-1 and data[y][x+1] in arrow:
                c += 1
            if y > 0 and data[y-1][x] in arrow:
                c += 1
            if y < Y-1 and data[y+1][x] in arrow:
                c += 1
            if c >= 2:
                # It is an intersection
                intersections.append((x,y))


def find_next(start_x, start_y):
    deja_vu = set()
    queue = deque()
    trouves = []
    queue.append((start_x,start_y, 0))
    while len(queue) > 0:
        x, y, d = queue.popleft()
        if not (x, y) in deja_vu:
            deja_vu.add((x, y))
            if (x, y) in intersections and (x, y) != (start_x, start_y):
                trouves.append((x, y, d))
                continue
            elif data[y][x] != '#':
                if x > 0 and data[y][x-1] != '#':
                    queue.append((x-1,y,d+1))
                if x < X-1 and data[y][x+1] != '#':
                    queue.append((x+1,y,d+1))
                if y > 0 and data[y-1][x] != '#':
                    queue.append((x,y-1,d+1))
                if y < Y-1 and data[y+1][x] != '#':
                    queue.append((x,y+1,d+1))
    return trouves

for x, y in intersections:
    # Find nearest intersection
    if (x,y) == END:
        continue
    trouves = find_next(x, y)
    for x2, y2, d in trouves:
        g.add_edge((x,y), (x2,y2), d)
        
print(g.adjency)
print(g.reverse_adjency)
