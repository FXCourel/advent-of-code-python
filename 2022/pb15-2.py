import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

def distance(x1, x2, y1, y2):
    return abs(x1-x2)+abs(y1-y2)

data = getInput.matriceBasique(' ')
locations = []
print(data)
be = []
y = 10000000
x = 10000000
ymax = 0
xmax = 0

for e in data:

    if int(e[2][2:-1]) < x:
        x = int(e[2][2:-1])
    if int(e[2][2:-1]) > xmax:
        xmax = int(e[2][2:-1])
    if int(e[3][2:-1]) < y:
        y = int(e[3][2:-1])
    if int(e[3][2:-1]) > ymax:
        ymax = int(e[3][2:-1])
    be.append([e[8][2:-1], e[9][2::]])
    locations.append(["S", [e[2][2:-1], e[3][2:-1]]])
    locations.append(["B", [e[8][2:-1], e[9][2::]]])
convert_str_array_to_int(locations)
convert_str_array_to_int(be)
beacons = []
for b in be:
    if not b in beacons:
        beacons.append(b)

for loc in locations:
    if loc[0] != "S":
        continue

    d=[distance(loc[1][0], b[0], loc[1][1], b[1]) for b in beacons]
    dmin = min(d)
    loc.append(dmin)



# print(locations, len(beacons))
n = 0
print("x:",x,"->",xmax)
print("y:",y,"->",ymax)
input()
while y <= ymax:
# while y <= 4000000:
    if y%100000 == 0:
        print(y)
    x = 0
    while x <= xmax:
    # while x <= 4000000:
        res = -1
        b = []

        for loc in locations:

            if loc[0] != "S":
                continue
            delta = loc[2]-distance(loc[1][0], x, loc[1][1], y)
            if delta > res:
                res = delta
                b = loc
        if res < 0:
            print(x, y)
            print(4000000*x+y)
            exit()
        x += res+1
    y += 1
