from collections import defaultdict
from math import isqrt
from pathlib import Path

try:
    manual = Path("inputs/day06.txt").read_text()
    alignment = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    destination = 2026
except FileNotFoundError:
    manual = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""[1:]
    alignment = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    destination = 7
manual = manual.splitlines()

lights = defaultdict(list)
for line in manual:
    light, *connected = map(int, line.replace("-", ",").split(","))
    lights[light] += connected
    for neighbour in connected:
        lights[neighbour].append(light)

corners = [light for light, connected in lights.items() if len(connected) == 2]
hops = defaultdict(dict)
for corner in corners:
    seen = {corner}
    current = {corner}
    distance = 0
    while current:
        for light in current:
            hops[corner][light] = distance
        distance += 1
        following = set()
        for light in current:
            following.update(lights[light])
        current = following - seen
        seen |= current

for light in lights:
    distances = {hops[corner][light] for corner in corners}
    if len(distances) == 1:
        print("answer 1:", light)

corner1, *others = corners
corner2 = min(others, key=lambda other: hops[corner1][other])
edge = isqrt(len(lights)) - 1
grid = {}
for light in lights:
    difference = hops[corner1][light] - hops[corner2][light]
    column = (difference + edge) // 2
    row = hops[corner1][light] - column
    grid[light] = (row, column)

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
for dx_row, dy_row in directions:
    for dx_column, dy_column in directions:
        starts = set()
        for light in alignment:
            row, column = grid[light]
            x, y = alignment[light]
            start_x = x - row * dx_row - column * dx_column
            start_y = y - row * dy_row - column * dy_column
            starts.add((start_x, start_y))
        if len(starts) == 1:
            corner1_x, corner1_y = starts.pop()
            row, column = grid[destination]
            x = corner1_x + row * dx_row + column * dx_column
            y = corner1_y + row * dy_row + column * dy_column
            print("answer 2:", f"{x},{y}")
