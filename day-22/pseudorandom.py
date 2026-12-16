#! /usr/bin/env python

import sys
from itertools import islice
from typing import Generator

lines = []
for line in sys.stdin:
    lines.append(line.rstrip("\n"))


def evolve(secret: int) -> int:
    result = ((secret << 6) ^ secret) % 16777216
    result = ((result >> 5) ^ result) % 16777216
    result = ((result << 11) ^ result) % 16777216
    return result


def rnd_generator(secret: int, end: int | None = None) -> Generator[int]:

    result = secret
    it = 0
    while end is None or it < end:
        result = evolve(result)
        yield result
        it += 1


# print("\n".join(str(n) for n in rnd_generator(123, 10)))

stop = 2000
print(
    "Part 1:",
    sum(next(islice(rnd_generator(int(l), stop), stop - 1, stop)) for l in lines),
)
