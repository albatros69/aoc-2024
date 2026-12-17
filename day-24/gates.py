#! /usr/bin/env python

import sys
from itertools import permutations

lines = []
for line in sys.stdin:
    lines.append(line.rstrip("\n"))


class Rule:
    variable: str
    depends: tuple
    ope: str

    def __init__(self, l: str) -> None:
        r, _, self.variable = l.partition(" -> ")
        x, self.ope, y = r.split()
        self.depends = (x, y)

    def __repr__(self) -> str:
        return f"{{}} {self.ope} {{}}".format(*self.depends)

    @property
    def is_defined(self) -> bool:
        return set(self.depends) <= values.keys()

    def eval(self) -> bool:
        x, y = self.depends
        match self.ope:
            case "AND":
                return values[x] & values[y]
            case "OR":
                return values[x] | values[y]
            case "XOR":
                return values[x] ^ values[y]
            case _:
                raise ValueError


values = {}
rules = []
for l in lines:
    if ": " in l:
        x, _, v = l.partition(": ")
        values[x] = bool(int(v))
    elif "->" in l:
        rules.append(Rule(l))

todo = {r.variable for r in rules}
# print(values, rules)
while todo:
    for rule in (r for r in rules if r.is_defined):
        values[rule.variable] = rule.eval()
        todo.discard(rule.variable)

# print(values)
print(
    "Part 1:",
    int(
        "".join(
            f"{values[z]:b}"
            for z in sorted((x for x in values if x.startswith("z")), reverse=True)
        ),
        base=2,
    ),
)
