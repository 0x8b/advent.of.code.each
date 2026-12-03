import pathlib

from utils import *

data = pathlib.Path("../../data/2026/02.txt").read_text(encoding="utf-8")
lines = data.strip().split("\n")

print(lines)
