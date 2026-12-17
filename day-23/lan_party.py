#! /usr/bin/env python

import sys
from collections import defaultdict
from itertools import combinations

lines = []
for line in sys.stdin:
    lines.append(line.rstrip("\n"))

adjacency = defaultdict(set)
for l in lines:
    c1, _, c2 = l.partition("-")
    adjacency[c1].update((c1, c2))
    adjacency[c2].update((c1, c2))
adjacency = dict(adjacency.items())


all_three_starting_w_t = {
    frozenset((a, b, c))
    for a, b, c in combinations(adjacency, 3)
    if {a, b} <= adjacency[c]
    and a in adjacency[b]
    and any(t.startswith("t") for t in (a, b, c))
}

print("Part 1:", len(all_three_starting_w_t))

all_three_starting_w_t = set()
for k in adjacency:
    for n in adjacency[k] - {k}:
        all_three_starting_w_t.update(
            frozenset((k, n, a))
            for a in adjacency[k] & adjacency[n] - {k, n}
            if any(x.startswith("t") for x in (k, n, a))
        )

print("Part 1(bis):", len(all_three_starting_w_t))


def all_connected(group: set):
    return all(group <= adjacency[c] for c in group)


groups = set()
seen = set()
for k in adjacency:
    if k in seen:
        continue
    group = set((k,))
    queue = [k]
    while all_connected(group) and queue:
        current = queue.pop()
        for n in adjacency[current]:
            if n in group or not all_connected(group | {n}):
                continue
            group.add(n)
            queue.append(n)
    seen.update(group)
    groups.add(frozenset(group))

print("Part 2:", ",".join(sorted(max(groups, key=len))))
