import math
import pathlib
from collections import Counter

from utils import *

data = pathlib.Path("../../data/2026/01.txt").read_text(encoding="utf-8")

nums = ints(data)

counter = Counter(nums)

part_1 = math.prod(id for id, _ in counter.most_common(3))

print(part_1)

part_2 = math.prod(id for id, _ in counter.most_common()[-3:])

print(part_2)