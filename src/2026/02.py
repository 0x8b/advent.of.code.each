import pathlib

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
