import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(' ')

def distance(h, t):
    return abs(h[0]-t[0]) <= 1 and abs(h[1]-t[1]) <= 1
def distanceabs(h, t):
    return abs(h[0])
convert_str_array_to_int(data)
dejavu = set()

H = (0,0)
T = (0,0)
dejavu.add(T)
for e in data:
    if e[0] == 'R':
        for i in range(e[1]):
            input()
            printMapFromCoords([H, T, [(-10, -10),(10, 10)]])
            H = (H[0]+1, H[1])
            if not distance(H, T):
                T = (H[0]-1, H[1])
            dejavu.add(T)
    if e[0] == 'L':
        for i in range(e[1]):
            input()
            printMapFromCoords([H, T, (-10, -10),(10, 10)])
            H = (H[0]-1, H[1])
            if not distance(H, T):
                T = (H[0]+1, H[1])
            dejavu.add(T)
    if e[0] == 'U':
        for i in range(e[1]):
            input()
            printMapFromCoords([H, T, (-10, -10),(10, 10)])
            H = (H[0], H[1]+1)
            if not distance(H, T):
                T = (H[0], H[1]-1)
            dejavu.add(T)
    if e[0] == 'D':
        for i in range(e[1]):
            input()
            printMapFromCoords([H, T, (-10, -10),(10, 10)])
            H = (H[0], H[1]-1)
            if not distance(H, T):
                T = (H[0], H[1]+1)
            dejavu.add(T)

print(len(dejavu))