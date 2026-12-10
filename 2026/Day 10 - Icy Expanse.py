from collections import deque
from heapq import heappop, heappush
from pathlib import Path

try:
    expanse = Path("inputs/day10.txt").read_text()
except FileNotFoundError:
    expanse = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
"""[1:]
    expanse = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""[1:]


def shortest_path(robots, grid):
    distance = {xy: 0 for xy, cell in grid.items() if cell == "S"}
    queue = deque(distance)
    while queue:
        x, y = queue.popleft()
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            step = (x + dx, y + dy)
            if grid[step] != "#" and step not in distance:
                distance[step] = distance[x, y] + 1
                queue.append(step)

    visit_points = [(max(distance[robot] for robot in robots), 0, robots)]
    visited = set()
    while visit_points:
        _, instructions, robots = heappop(visit_points)
        if all(grid[robot] == "S" for robot in robots):
            return instructions

        if robots in visited:
            continue
        visited.add(robots)

        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            moved = []
            for x, y in robots:
                if grid[x + dx, y + dy] != "#":
                    x, y = x + dx, y + dy
                moved.append((x, y))
            moved = tuple(moved)
            if moved not in visited:
                estimate = instructions + 1 + max(distance[robot] for robot in moved)
                heappush(visit_points, (estimate, instructions + 1, moved))
    print("no shelter reachable :o")
    return 0


product = 1
for region in expanse.split("\n\n"):
    grid = {(i, j): cell for i, row in enumerate(region.splitlines()) for j, cell in enumerate(row)}
    robots = [xy for xy, cell in grid.items() if cell == "@"]
    product *= sum(shortest_path((robot,), grid) for robot in robots)
print("answer 1:", product)

product = 1
for region in expanse.split("\n\n"):
    grid = {(i, j): cell for i, row in enumerate(region.splitlines()) for j, cell in enumerate(row)}
    robots = tuple(xy for xy, cell in grid.items() if cell == "@")
    product *= shortest_path(robots, grid)
print("answer 2:", product)
