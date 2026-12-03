from pathlib import Path

try:
    forest = Path("inputs/day03.txt").read_text()
except FileNotFoundError:
    forest = """
#...#
.....
.....
.....
#...#
"""[1:]
    forest = """
#.#.#
.....
#.#.#
.....
#.#.#
"""[1:]
    forest = """
#####
#####
#####
#####
#####
"""[1:]
    forest = """
.#...
....#
.....
#....
...#.
"""[1:]
    forest = """
#.###
.##.#
##.##
.#.#.
.##.#
"""[1:]
    forest = """
#######
#######
#######
#######
#######
#######
#######
"""[1:]
forest = forest.splitlines()

trees = {(x, y) for x, row in enumerate(forest) for y, cell in enumerate(row) if cell == "#"}

count = 0
for x, y in trees:
    for delta in range(1, len(forest) - max(x, y)):
        count += {(x + delta, y), (x, y + delta), (x + delta, y + delta)} <= trees
print("answer 1:", count)

count = 0
for x, y in trees:
    for delta in range(1, len(forest)):
        for a in range(delta):
            b = delta - a
            count += {(x + a, y + b), (x - b, y + a), (x + a - b, y + a + b)} <= trees
print("answer 2:", count)
