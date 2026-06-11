import Inputs.input as getInput


class Node():

    def __init__(self, type, x, y) -> None:
        self.x = x
        self.y = y
        self.type = type

    def __str__(self) -> str:
        return f"({self.type} {self.x}, {self.y})"

    def __repr__(self) -> str:
        return self.__str__()

    def __hash__(self) -> int:
        return hash((self.x, self.y))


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

    def BFS(self, start):
        visited = set()
        queue = [(start, 0)]
        maximum = 0
        while len(queue) > 0:
            node, dist = queue.pop(0)
            if node not in visited:
                if dist > maximum:
                    maximum = dist
                visited.add(node)
                if node in self.adjency:
                    neighbours = self.adjency[node]
                    for neighbour in neighbours:
                        queue.append((neighbour, dist+1))
        return visited, maximum

    def DFS(self, start):

        visited = set()
        path = []
        stack = [(start, 0)]
        maximum = 0
        while stack:
            node, dist = stack.pop()
            if node not in visited:
                if dist > maximum:
                    maximum = dist
                visited.add(node)
                path.append(node)
                if node in self.adjency:
                    neighbours = self.adjency[node]
                    for neighbour in neighbours:
                        stack.append((neighbour, dist+1))
        return path

    def DFS2(self, start):
        visited = set()
        stack = start
        while stack:
            node = stack.pop()
            if node not in visited:
                visited.add(node)
                if node in self.adjency:
                    neighbours = self.adjency[node]
                    for neighbour in neighbours:
                        stack.append(neighbour)
        return visited

data = getInput.colonneBasique()

g = Graph()

matrice = []

# Construct the nodes:
for y in range(len(data)):
    matrice.append([])
    for x in range(len(data[y])):
        matrice[y].append(Node(data[y][x], x, y))

Y = len(data)
X = len(data[0])

START = None


for y in range(Y):
    for x in range(X):
        #print(matrice[y][x])
        match matrice[y][x].type:
            case '.':
                continue
            case '|':
                if y > 0:
                    g.add_edge(matrice[y][x], matrice[y-1][x])
                if y < Y-1:
                    g.add_edge(matrice[y][x], matrice[y+1][x])
            case '-':
                if x > 0:
                    g.add_edge(matrice[y][x], matrice[y][x-1])
                if x < X-1:
                    g.add_edge(matrice[y][x], matrice[y][x+1])
            case 'L':
                if y > 0:
                    g.add_edge(matrice[y][x], matrice[y-1][x])
                if x < X-1:
                    g.add_edge(matrice[y][x], matrice[y][x+1])
            case 'J':
                if y > 0:
                    g.add_edge(matrice[y][x], matrice[y-1][x])
                if x > 0:
                    g.add_edge(matrice[y][x], matrice[y][x-1])
            case '7':
                if y < Y-1:
                    g.add_edge(matrice[y][x], matrice[y+1][x])
                if x > 0:
                    g.add_edge(matrice[y][x], matrice[y][x-1])
            case 'F':
                if y < Y-1:
                    g.add_edge(matrice[y][x], matrice[y+1][x])
                if x < X-1:
                    g.add_edge(matrice[y][x], matrice[y][x+1])
            case 'S':
                # Personal input
                g.add_edge(matrice[y][x], matrice[y+1][x])
                g.add_edge(matrice[y][x], matrice[y-1][x])
                START = matrice[y][x]


def solve_a():
    return g.BFS(START)[1]


def solve_b():


    dfs = g.DFS(START)
    polygon = [(node.x, node.y) for node in dfs]
    extented_data = [['.'] * 2 * X for _ in range(2 * Y)]

    for i in range(len(dfs)):
        n = dfs[i]
        next = dfs[(i+1) % len(dfs)]
        n.y, n.x
        extented_data[2*n.y][2*n.x] = n.type
        dx = next.x - n.x
        dy = next.y - n.y
        if dx == 1:
            extented_data[2*n.y][2*n.x+1] = '-'
        elif dx == -1:
            extented_data[2*n.y][2*n.x-1] = '-'
        elif dy == 1:
            extented_data[2*n.y+1][2*n.x] = '|'
        elif dy == -1:
            extented_data[2*n.y-1][2*n.x] = '|'

    g2 = Graph()
    for y in range(2*Y):
        for x in range(2*X):
            if extented_data[y][x] == '.':
                if y > 0 and extented_data[y-1][x] == '.':
                    g2.add_edge((x, y), (x, y-1))
                if y < 2*Y-1 and extented_data[y+1][x] == '.':
                    g2.add_edge((x, y), (x, y+1))
                if x > 0 and extented_data[y][x-1] == '.':
                    g2.add_edge((x, y), (x-1, y))
                if x < 2*X-1 and extented_data[y][x+1] == '.':
                    g2.add_edge((x, y), (x+1, y))

    start_locations = [(x, y) for x in range(2*X) for y in range(2*Y) if x % 2 == 0 and y % 2 == 0 and (x == 0 or x == 2*X-1 or y == 0 or y == 2*Y-1) and extented_data[y][x] == '.']
    dfs2 = g2.DFS2(start_locations)

    c = 0

    for y in range(2*Y):
        for x in range(2*X):
            if x % 2 == 0 and y % 2 == 0:
                if (x, y) in dfs2:
                    continue
                elif extented_data[y][x] != '.':
                    continue
                else:
                    c += 1

    return c



print("=-=-=-=-= AoC 2023 Day 10 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())