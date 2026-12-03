import sys

forest = {}
x = y = xmax = ymax = 0

with open(sys.argv[1], "r") as f:

    for line in f:
        line = line.strip()
        for c in line:
            forest[(x, y)] = c
            x += 1
            if x > xmax:
                xmax = x
        y += 1
        if y > ymax:
            ymax = y
        x = 0

squares = 0

for y in range(0, ymax):
    for x in range(0, xmax):
        if forest[(x,y)] == "#":
            for sx in range(x + 1, xmax):
                sy = (sx - x) + y
                try:
                    if forest[(sx, y)] == "#":
                        if forest[(x, sy)] == "#":
                            if forest[(sx, sy)] == "#":
                                squares += 1
                except KeyError:
                    continue

print(squares)
