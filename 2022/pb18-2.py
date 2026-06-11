import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(',')
convert_str_array_to_int(data)

contour = set()
xmin = 1000
ymin = 1000
zmin = 1000
xmax = 0
ymax = 0
zmax = 0

for pierre in data:

    pierre[0] += 2
    pierre[1] += 2
    pierre[2] += 2

    if pierre[0] < xmin:
        xmin = pierre[0]
    if pierre[1] < ymin:
        ymin = pierre[1]
    if pierre[2] < zmin:
        zmin = pierre[2]
    if pierre[0] > xmax:
        xmax = pierre[0]
    if pierre[1] > ymax:
        ymax = pierre[1]
    if pierre[2] > zmax:
        zmax = pierre[2]

print(xmin, xmax, ymin, ymax, zmin, zmax)

for x in range(xmax+2):
    for y in range(ymax+2):
        contour.add((x, y, 0))
        contour.add((x, y, zmax+2))
for z in range(zmax+2):
    for y in range(ymax+2):
        contour.add((0, y, z))
        contour.add((xmax+2, y, z))
for x in range(xmax+2):
    for z in range(zmax+2):
        contour.add((x, 0, z))
        contour.add((x, ymax+2, z))

print(contour)
print(len(contour))

contour.add((1, 1, 1))

changed = True
while changed:
    changed = False
    temp = contour.copy()
    for air in temp:
        if 0 in air or air[0] == xmax+2 or air[1] == ymax+2 or air[2] == zmax+2:
            continue
        print(air)
        if not (air[0]+1, air[1], air[2]) in contour and not [air[0]+1, air[1], air[2]] in data:
            contour.add((air[0]+1, air[1], air[2]))
            changed = True
            print("x+1")
        if not (air[0]-1, air[1], air[2]) in contour and not [air[0]-1, air[1], air[2]] in data:
            contour.add((air[0]-1, air[1], air[2]))
            changed = True
            print("x-1")
        if not (air[0], air[1]+1, air[2]) in contour and not [air[0], air[1]+1, air[2]] in data:
            contour.add((air[0], air[1]+1, air[2]))
            changed = True
            print("y+1")
        if not (air[0], air[1]-1, air[2]) in contour and not [air[0], air[1]-1, air[2]] in data:
            contour.add((air[0], air[1]-1, air[2]))
            changed = True
            print("y-1")
        if not (air[0], air[1], air[2]+1) in contour and not [air[0], air[1], air[2]+1] in data:
            contour.add((air[0], air[1], air[2]+1))
            print("z+1")
            changed = True
        if not (air[0], air[1], air[2]-1) in contour and not [air[0], air[1], air[2]-1] in data:
            contour.add((air[0], air[1], air[2]-1))
            changed = True
            print("z-1")

    print()
print(contour)
print(len(contour))

s = 0

for air in contour:
    if 0 in air or air[0] == xmax+2 or air[1] == ymax+2 or air[2] == zmax+2:
            continue

    if not (air[0]+1, air[1], air[2]) in contour:
        s += 1

    if not (air[0]-1, air[1], air[2]) in contour:
        s += 1

    if not (air[0], air[1]+1, air[2]) in contour:
        s += 1

    if not (air[0], air[1]-1, air[2]) in contour:
        s += 1

    if not (air[0], air[1], air[2]+1) in contour:
        s += 1

    if not (air[0], air[1], air[2]-1) in contour:
        s += 1

print(s)