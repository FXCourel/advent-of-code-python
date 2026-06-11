import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from Modules.map import *

data = getInput.tableauDoubleEntree()
convert_str_array_to_int(data)
Y = len(data)
X = len(data[0])

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

allowed = {
    UP: [UP, LEFT, RIGHT],
    DOWN: [DOWN, LEFT, RIGHT],
    LEFT: [UP, DOWN, LEFT],
    RIGHT: [UP, DOWN, RIGHT]
}

restrict = {
    UP: [LEFT, RIGHT],
    DOWN: [LEFT, RIGHT],
    LEFT: [UP, DOWN],
    RIGHT: [UP, DOWN]
}

def print_path(path):
    for y in range(Y):
        for x in range(X):
            if (x, y) in path:
                print("#", end="")
            else:
                print(data[y][x], end="")
        print()

class Node():

    def __init__(self, value, direction, consecutive, tag) -> None:
        self.tag = tag
        self.direction = direction
        self.consecutive = consecutive
        self.value = value

    def __hash__(self) -> int:
        return hash((self.tag, self.direction, self.consecutive))

    def __str__(self) -> str:
        if self.direction == UP:
            dir = "UP"
        elif self.direction == DOWN:
            dir = "DOWN"
        elif self.direction == LEFT:
            dir = "LEFT"
        elif self.direction == RIGHT:
            dir = "RIGHT"
        return f"Node({self.tag[0]} {self.tag[1]} {dir} {self.consecutive} {self.value})"

    def __repr__(self) -> str:
        return self.__str__()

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

    def heapify(self):
        for i in range(self.size//2, -1, -1):
            self.percoler_down(i)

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

    def dijkstra(self, starts, ends):
        visited = set()
        queue = Heap()
        for start in starts:
            queue.add(HeapNode(start, 0))
        while True:
            heapnode = queue.remove_min()
            node, dist = heapnode.node, heapnode.dist
            if node in ends:
                return dist
            if node not in visited:
                visited.add(node)
                if node in self.adjency:
                    neighbours = self.adjency[node]
                    for neighbour in neighbours:
                        queue.add(HeapNode(neighbour, dist + neighbour.value))

    def find_path(self, path, end):
        node = end
        chemin = []
        while node:
            chemin.append(node)
            node = path[node]
        return chemin

def solve(min_turn, max_straight):
    # Construction du graphe
    matrice = []
    # Construct the nodes:
    for y in range(Y):
        matrice.append([])
        for x in range(X):
            dic = {consec: {di: Node(data[y][x], di, consec, (x, y)) for di in allowed} for consec in range(max_straight)}
            matrice[y].append(dic)
    g = Graph()
    min_turn -= 1
    for y in range(Y):
        for x in range(X):
            for consec in range(max_straight):
                dic = matrice[y][x][consec]
                if y > 0:
                    if consec >= min_turn:
                        for di in restrict[UP]:
                            g.add_edge(dic[di], matrice[y-1][x][0][UP])
                    if consec < max_straight - 1:
                        g.add_edge(dic[UP], matrice[y-1][x][consec+1][UP])
                if y < Y-1:
                    if consec >= min_turn:
                        for di in restrict[DOWN]:
                            g.add_edge(dic[di], matrice[y+1][x][0][DOWN])
                    if consec < max_straight - 1:
                        g.add_edge(dic[DOWN], matrice[y+1][x][consec+1][DOWN])
                if x > 0:
                    if consec >= min_turn:
                        for di in restrict[LEFT]:
                            g.add_edge(dic[di], matrice[y][x-1][0][LEFT])
                    if consec < max_straight - 1:
                        g.add_edge(dic[LEFT], matrice[y][x-1][consec+1][LEFT])
                if x < X-1:
                    if consec >= min_turn:
                        for di in restrict[RIGHT]:
                            g.add_edge(dic[di], matrice[y][x+1][0][RIGHT])
                    if consec < max_straight - 1:
                        g.add_edge(dic[RIGHT], matrice[y][x+1][consec+1][RIGHT])

    starts = [matrice[0][0][0][DOWN], matrice[0][0][0][RIGHT]]
    ends = [matrice[Y-1][X-1][i][DOWN] for i in range(min_turn, max_straight)] + [matrice[Y-1][X-1][i][RIGHT] for i in range(min_turn, max_straight)]
    return g.dijkstra(starts, ends)


def solve_a():
    return solve(1, 3)


def solve_b():
    return solve(4, 10)



print("=-=-=-=-= AoC 2023 Day 17 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())