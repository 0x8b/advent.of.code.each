import pathlib
from itertools import combinations

from utils import *

data = pathlib.Path("../../data/2026/03.txt").read_text(encoding="utf-8")

m = [[x == "#" for x in y] for y in matrix(data, separator="")]

part_1 = 0

for yi, ys in enumerate(m):
    for x1, x2 in combinations(find_indices(ys, lambda x: x), 2):
        dx = abs(x2 - x1)

        if yi + dx < len(m):
            if m[yi + dx][x1] and m[yi + dx][x2]:
                part_1 += 1

print(part_1)

part_2 = 0
points = set()


for y, row in enumerate(m):
    for x, val in enumerate(row):
        if val:
            points.add((x, y))

for x1, y1 in points:
    for x2, y2 in points:
        if (x1, y1) == (x2, y2):
            continue

        if x2 > x1 and y2 >= y1:
            dx = x2 - x1
            dy = y2 - y1

            if (x1 - dy, y1 + dx) in points and (x2 - dy, y2 + dx) in points:
                part_2 += 1

print(part_2)
