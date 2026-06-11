import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *


def solve_a():

    data = getInput.colonneSeparesEspaces()
    # print(data[0], data[1], len(data))
    ranges = data[0]
    points = data[1]
    ranges = [tuple(map(int, r.split('-'))) for r in ranges]
    # print(ranges)

    fresh = 0
    for n in points:
        n = int(n)
        for r in ranges:
            if r[0] <= n <= r[1]:
                # print(f"{n} in {r}")
                fresh += 1
                break
    return fresh


def solve_b():

    import itertools
    data = getInput.colonneSeparesEspaces()[0]
    rr = [ [ int( ( p := l.split( '-' ) )[ 0 ] ), int( p[ 1 ] ) + 1 ]
            for l in data]
    print("Segments", end="")
    print([ (a1, b1-1) for a1, b1 in itertools.pairwise( sorted( sum( rr, [] ) ) ) if any( a2 <= a1 < b1 <= b2 for a2, b2 in rr )])


    print( sum( b1 - a1
                for a1, b1 in itertools.pairwise( sorted( sum( rr, [] ) ) )
                if any( a2 <= a1 < b1 <= b2
                        for a2, b2 in rr ) ) )

    data = getInput.colonneSeparesEspaces()[0]
    ranges = [tuple(map(int, r.split('-'))) for r in data]
    # print(ranges)
    segments = []
    for rmin, rmax in ranges:
        # Find rmin
        found = False
        print("Inserting range:", (rmin, rmax))
        for i, (smin, smax) in enumerate(segments):
            if smin <= rmin <= smax:
                # Fin rmax
                if rmax <= smax:
                    found = True
                    break # Included
                eliminate = 0
                for j in range(i+1, len(segments)):
                    eliminate += 1
                    smin2, smax2 = segments[j]
                    if rmax > smax2:
                        continue
                    elif smin2 <= rmax <= smax2:
                        break
                    elif rmax < smin2:
                        eliminate -= 1
                        overwrite_next = False
                        smax2 = segments[j-1][1]
                        break
                stop = j
                for n in range(eliminate-1):
                    segments.pop(i)
                segments[i] = (smin, rmax if rmax > smax2 else smax2)
                found = True
                break
            elif rmin < smin:
                # Insert here
                eliminate = 0
                overwrite_next = True
                for j in range(i, len(segments)):
                    eliminate += 1
                    smin2, smax2 = segments[j]
                    if rmax > smax2:
                        continue
                    elif smin2 <= rmax <= smax2:
                        break
                    elif rmax < smin2:
                        eliminate -= 1
                        overwrite_next = False
                        break
                for _ in range(eliminate-1):
                    segments.pop(i)
                segments.insert(i, (rmin, max(rmax, segments[i][1]) if eliminate > 0 else rmax))
                if overwrite_next: segments.pop(i+1)
                found = True
                break
        if not found:
            segments.append((rmin, rmax))
        print("Segments:",segments) 
    return sum(smax - smin + 1 for smin, smax in segments)


print("=-=-=-=-= AoC 2025 Day 5 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
