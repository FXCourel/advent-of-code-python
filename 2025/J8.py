import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):
        return f"Point({self.x}, {self.y}, {self.z})"
    def __repr__(self):
        return self.__str__()
    @staticmethod
    def euclidean_distance(p1, p2):
        return ((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 + (p1.z - p2.z) ** 2) ** 0.5


def solve_a():

    data = getInput.matriceBasique(",")
    convert_str_array_to_int(data)
    data = [Point(*x) for x in data]
    euclidean_distances = []
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            dist = Point.euclidean_distance(data[i], data[j])
            euclidean_distances.append((dist, (data[i], data[j])))
    euclidean_distances.sort(key=lambda x: x[0])
    # print(data)
    # print(euclidean_distances)

    union_find = [i for i in range(len(data))]
    indices = {data[i]: i for i in range(len(data))}
    def find(x):
        if union_find[x] != x:
            union_find[x] = find(union_find[x])
        return union_find[x]
    def union(x, y):
        rootX = find(x)
        rootY = find(y)
        if rootX != rootY:
            union_find[rootY] = rootX
    for dist, (p1, p2) in euclidean_distances[:1000]:
        union(indices[p1], indices[p2])
    class_sizes = {}
    for i in range(len(data)):
        root = find(i)
        if root not in class_sizes:
            class_sizes[root] = 0
        class_sizes[root] += 1
    l=list(class_sizes.values())
    # print(l)
    l.sort()
    # print(l)
    return l[-1] * l[-2] * l[-3]


def solve_b():

    data = getInput.matriceBasique(",")
    convert_str_array_to_int(data)
    data = [Point(*x) for x in data]
    euclidean_distances = []
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            dist = Point.euclidean_distance(data[i], data[j])
            euclidean_distances.append((dist, (data[i], data[j])))
    euclidean_distances.sort(key=lambda x: x[0])
    # print(data)
    # print(euclidean_distances)

    union_find = [i for i in range(len(data))]
    indices = {data[i]: i for i in range(len(data))}
    def find(x):
        if union_find[x] != x:
            union_find[x] = find(union_find[x])
        return union_find[x]
    def union(x, y):
        rootX = find(x)
        rootY = find(y)
        if rootX != rootY:
            union_find[rootY] = rootX
    for dist, (p1, p2) in euclidean_distances:
        union(indices[p1], indices[p2])
        if len(set([find(i) for i in range(len(union_find))])) == 1:
            return p1.x * p2.x


print("=-=-=-=-= AoC 2025 Day X =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
