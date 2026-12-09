from itertools import count
from pathlib import Path

try:
    mainboard = Path("inputs/day09.txt").read_text()
except FileNotFoundError:
    mainboard = """
...#..
......
F...F.
L..7..
......
...#..
"""[1:]
    mainboard = """
F-7
|#|
L-J
"""[1:]
    mainboard = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""[1:]
mainboard = mainboard.splitlines()

connectors = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "F": [(1, 0), (0, 1)],
    "7": [(1, 0), (0, -1)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
}
print_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

grid = {(x, y): tile for x, row in enumerate(mainboard) for y, tile in enumerate(row)}


def fill(grid, damaged, part2=False):
    while damaged:
        x, y = damaged.pop()
        possible = set()
        for shape, deltas in connectors.items():
            for dx, dy in directions:
                neighbour = grid.get((x + dx, y + dy), "#")
                if neighbour == ".":
                    continue
                connection = (dx, dy) in deltas
                connected = (-dx, -dy) in connectors.get(neighbour, [])
                if connection != connected:
                    break
            else:
                possible.add(shape)
        if grid[x, y] == ".":
            if part2 and not possible:
                return False
            if len(possible) != 1:
                continue
            grid[x, y] = possible.pop()
        elif part2 and grid[x, y] not in possible:
            return False

        if part2:
            previous, (a, b) = (x, y), (x, y)
            for i in count(1):
                for dx, dy in connectors[grid[a, b]]:
                    if (a + dx, b + dy) != previous:
                        break
                previous, (a, b) = (a, b), (a + dx, b + dy)
                if grid[a, b] not in connectors:
                    break
                if (a, b) == (x, y):
                    if i < usable_board:
                        return False
                    break

        damaged |= {(x + dx, y + dy) for dx, dy in directions if grid.get((x + dx, y + dy)) == "."}
    return True


fill(grid, {position for position, tile in grid.items() if tile == "."})
print("answer 1:", sum(print_times[tile] * (1 + x + 1000 * y) for (x, y), tile in grid.items() if tile in print_times))

usable_board = sum(tile != "#" for tile in grid.values())
changed = True
while changed:
    changed = False
    for x, y in [position for position, tile in grid.items() if tile == "."]:
        if grid[x, y] != ".":
            continue
        possibilities = set()
        for shape in connectors:
            attempt = dict(grid)
            attempt[x, y] = shape
            if fill(attempt, {(x, y)}, True):
                possibilities.add(shape)
        if len(possibilities) == 1:
            grid[x, y] = possibilities.pop()
            fill(grid, {(x, y)}, True)
            changed = True
print("answer 2:", sum(print_times[tile] * (1 + x + 1000 * y) for (x, y), tile in grid.items() if tile in print_times))
