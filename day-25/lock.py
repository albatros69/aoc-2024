#! /usr/bin/env python

import sys

lines = []
for line in sys.stdin:
    lines.append(line.rstrip("\n"))


def count_cols(blck: str) -> tuple[int, ...]:
    tmp = blck.split("\n")
    return tuple(sum(tmp[y][x] == "#" for y in range(1, 6)) for x in range(5))


keys, locks = [], []
for block in ("\n".join(lines)).split("\n\n"):
    if block.startswith("#" * 5) and block.endswith("." * 5):
        locks.append(count_cols(block))
    elif block.startswith("." * 5) and block.endswith("#" * 5):
        keys.append(count_cols(block))


def overlap(lock: tuple, key: tuple) -> bool:
    return all(l + k <= 5 for l, k in zip(key, lock))


print("Part 1:", sum(sum(overlap(l, k) for k in keys) for l in locks))
