import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

def distance(x1, x2, y1, y2):
    return abs(x1-x2)+abs(y1-y2)
    

def spread(x, y, d):
    global beacons
    for i in range(x-d, x+d+1):
        for j in range(y-d, y+d+1):
            if distance(x, i, y, j) == d and [i, j] in beacons:
                return True
    return False

data = getInput.matriceBasique(' ')
locations = []
be = []
ymin = 0
xmin = 0
for e in data:
    if int(e[2][2:-1]) < xmin:
        xmin = int(e[2][2:-1])
    if int(e[8][2:-1]) < xmin:
        xmin = int(e[8][2:-1])
    if int(e[3][2:-1]) < xmin:
        xmin = int(e[3][2:-1])
    if int(e[9][2::]) < xmin:
        xmin = int(e[9][2::])
    be.append([e[8][2:-1], e[9][2::]])
    locations.append(["S", [e[2][2:-1], e[3][2:-1]]])
    locations.append(["B", [e[8][2:-1], e[9][2::]]])
convert_str_array_to_int(locations)
convert_str_array_to_int(be)
beacons = []
for b in be:
    if not b in beacons:
        beacons.append(b)
print(beacons)
# s = set()
# for b in beacons:
#     print(b)
#     s.add(b)
# beacons = s
# carte = [["." for _ in range(10000000)] for _ in range(10000000)]
print("Finished creating")
# center = (abs(xmin) + 50, abs(ymin)+50)
# carte[center[1]][center[0]] = "O"
# for e in locations:
#     try:
#         carte[center[1]+e[1][1]][center[0]+e[1][0]] = e[0]
#     except:
#         print(center[0]+e[1][0], center[1]+e[1][1])
#         exit()

for loc in locations:
    if loc[0] != "S":
        continue
    print(loc)
    d=[distance(loc[1][0], b[0], loc[1][1], b[1]) for b in beacons]
    dmin = min(d)
    loc.append(dmin)

yw = 2000000

inter = set()
print(locations, len(beacons))
n = 0
for loc in locations:
    if loc[0] != "S":
        continue
    t = False
    n+=1
    # for i in range(-100, 100):
    for i in range(-10000000, 10000000):
        res = 0 <= distance(loc[1][0], i, loc[1][1], yw) <= loc[2]
        if res:
            t= True
            if [i, yw] in beacons:
                continue
            inter.add(i)
            # print(i)
        if (not res) and t:
            break
    print(loc)
    print(n, "/ 35")

# printMatrice(carte)
# print(center)
# print(inter)
print(len(inter))
# print(carte[10+center[1]].count("#"))