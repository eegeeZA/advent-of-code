import re
from pathlib import Path

try:
    manual = Path("inputs/day07.txt").read_text()
except FileNotFoundError:
    manual = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""[1:]
manual = manual.splitlines()

rules = {}
for line in manual:
    name, _, *rule = re.findall(r"[-+]?\d+|\w+", line)
    rules[name] = rule

locations = {}
pending = ["SHOVEL"]
while pending:
    name = pending[-1]
    match rules[name]:
        case ["at", x, y]:
            locations[name] = (int(x), int(y))
        case [dx, dy, "from", other]:
            if other not in locations:
                pending.append(other)
                continue
            x, y = locations[other]
            locations[name] = (x + int(dx), y + int(dy))
        case ["between", a, "and", b]:
            missing = [end for end in (a, b) if end not in locations]
            if missing:
                pending += missing
                continue
            xa, ya = locations[a]
            xb, yb = locations[b]
            locations[name] = ((xa + xb) // 2, (ya + yb) // 2)
    pending.pop()
print("answer 1:", "{},{}".format(*locations["SHOVEL"]))

equations = []
for line in manual:
    name, _, *rule = re.findall(r"[-+]?\d+|\w+", line)
    match rule:
        case ["at", x, y]:
            equations.append({name: 1, "x": int(x), "y": int(y)})
        case [dx, dy, "from", other]:
            equations.append({name: 1, other: -1, "x": int(dx), "y": int(dy)})
        case ["between", a, "and", b]:
            equations.append({name: 2, a: -1, b: -1})
solved = {}
for equation in equations:
    for name in equation.keys() & solved.keys():
        factor = equation.pop(name)
        for key, value in solved[name].items():
            equation[key] = equation.get(key, 0) - factor * value
    unknowns = [key for key, factor in equation.items() if key.isupper() and factor]
    if not unknowns:
        continue
    name, *_ = unknowns
    factor = equation.pop(name)
    equation = {key: value / factor for key, value in equation.items()}
    for row in solved.values():
        if name in row:
            row_factor = row.pop(name)
            for key, value in equation.items():
                row[key] = row.get(key, 0) - row_factor * value
    solved[name] = equation
if "X" in solved:
    print("answer 2:", "{x:.0f},{y:.0f}".format(**solved["X"]))
