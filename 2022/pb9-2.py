import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(' ')

def distance(h, t):
    return abs(h[0]-t[0]) <= 1 and abs(h[1]-t[1]) <= 1
def distance2(h, t):
    return abs(h[0]-t[0]) <= 1 and abs(h[1]-t[1]) <= 1

def move(h, t):
    global prev
    global T
    if h[0]-t[0] > 1 and h[1]-t[1] > 1:
        return (t[0]+1, t[1]+1)
    elif h[0]-t[0] < 1 and h[1]-t[1] > 1:
        return (t[0]-1, t[1]+1)
    elif h[0]-t[0] < 1 and h[1]-t[1] < 1:
        return (t[0]-1, t[1]-1)
    elif h[0]-t[0] < 1 and h[1]-t[1] < 1:
        return (t[0]-1, t[1]-1)
    elif h[0]-t[0] < 1 and h[1]-t[1] == 0:
        return (t[0]-1, t[1])
    elif h[0]-t[0] > 1 and h[1]-t[1] == 0:
        return (t[0]+1, t[1])
    elif h[0]-t[0] == 0 and h[1]-t[1] > 1:
        return (t[0], t[1]+1)
    elif h[0]-t[0] == 0 and h[1]-t[1] < 1:
        return (t[0], t[1]-1)
    elif h[0]-t[0] == 1 and h[1]-t[1] > 1:
        return (t[0], t[1]+1)
    else:
        return prev[T]

convert_str_array_to_int(data)
dejavu = []
T = [(0,0) for i in range(10)]
prev = [(0,0) for i in range(10)]
dejavu.append(T[9])

for e in data:
    if e[0] == 'R':
        for i in range(e[1]):
            input()
            printMapFromCoords(T+dejavu, "0123456789#", "Last", True)
            T[0] = (T[0][0]+1, T[0][1])
            for j in range(1, 10):
                if not distance(T[j], T[j-1]):
                    T[j] = prev[j-1]
            dejavu.append(T[9])
            prev = T.copy()
    if e[0] == 'L':
        for i in range(e[1]):
            input()
            printMapFromCoords(T+dejavu, "0123456789#", "Last", True)
            T[0] = (T[0][0]-1, T[0][1])
            for j in range(1, 10):
                if not distance(T[j], T[j-1]):
                    T[j] = prev[j-1]
            dejavu.append(T[9])
            prev = T.copy()
    if e[0] == 'U':
        for i in range(e[1]):
            input()
            printMapFromCoords(T+dejavu, "0123456789#", "Last", True)
            T[0] = (T[0][0], T[0][1]+1)
            for j in range(1, 10):
                if not distance(T[j], T[j-1]):
                    T[j] = prev[j-1]
            dejavu.append(T[9])
            prev = T.copy()
    if e[0] == 'D':
        for i in range(e[1]):
            input()
            printMapFromCoords(T+dejavu, "0123456789#", "Last", True)
            T[0] = (T[0][0], T[0][1]-1)
            for j in range(1, 10):
                if not distance(T[j], T[j-1]):
                    T[j] = prev[j-1]
            dejavu.append(T[9])
            prev = T.copy()
print(dejavu)
dejavu = set(dejavu)
print(len(dejavu))