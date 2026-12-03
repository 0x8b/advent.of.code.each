import pathlib
from collections import Counter

from utils import *

data = pathlib.Path("../../data/2026/02.txt").read_text(encoding="utf-8")
instructions = list(data.strip())


def tape():
    while True:
        yield 'r'
        yield 'o'
        yield 'y'
        yield 'g'
        yield 'b'
        yield 'v'


t = tape()

next(t)

part_1 = 0
for i in instructions:
    while True:
        n = next(t)

        if n == i:
            part_1 += 1
            break

        part_1 += 1

print(part_1)


def distance(a, b):
    ai = "roygbv".index(a)
    bi = "roygbv".index(b)

    return bi - ai if bi > ai else 6 - (ai - bi)

part_2 = 0
t = tape()

remaining = list(data)
n = next(t)

while len(remaining) > 0:
    color = None
    m = 0

    for c in set(remaining):
        if (d := distance(n, c)) > m:
            m = d
            color = c

    remaining.remove(color)

    for _ in range(m):
        n = next(t)
        part_2 += 1

print(part_2)
