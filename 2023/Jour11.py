import Inputs.input as getInput


data = getInput.colonneBasique()

# Expansion cosmique
indexes_row = []
indexes_col = []
print(data)
for i in range(len(data)):
    data[i] = list(data[i])
    if not '#' in data[i]:
        indexes_row.append(i)
for j in range(len(data[0])):
    if not '#' in [data[i][j] for i in range(len(data))]:
        indexes_col.append(j)
X = len(data[0])
Y = len(data)

def solve(cost_empty):
    count = 0
    for galax_x in range(X):
        for galax_y in range(Y):
            if data[galax_y][galax_x] == '#':
                for x in range(X):
                    for y in range(Y):
                        if data[y][x] == '#' and (x, y) > (galax_x, galax_y):
                            min_x = min(x, galax_x)
                            max_x = max(x, galax_x)
                            min_y = min(y, galax_y)
                            max_y = max(y, galax_y)
                            range_x = range(min_x, max_x)
                            range_y = range(min_y, max_y)
                            for i in range_x:
                                if i in indexes_col:
                                    count += cost_empty
                                else:
                                    count += 1
                            for j in range_y:
                                if j in indexes_row:
                                    count += cost_empty
                                else:
                                    count += 1
    return count


def solve_a():
    return solve(2)

def solve_b():
    return solve(1_000_000)


print("=-=-=-=-= AoC 2023 Day 11 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())