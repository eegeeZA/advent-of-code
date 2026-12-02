from pathlib import Path

try:
    program = Path("inputs/day02.txt").read_text().strip()
except FileNotFoundError:
    program = "obbvb"
    program = "roygbv"
    program = "vbgyor"
    program = "vvvvvv"
    program = "rybryb"
    program = "vrvbvg"
    program = "groovyyoyo"
    program = "roygbvroygbvroygbv"
waypoints = "roygbv"

index = 0
for colour in program:
    index += (waypoints.index(colour) - index - 1) % len(waypoints) + 1
print("answer 1:", index)

index = 0
furthest = waypoints[0] + waypoints[:0:-1]
for colour in sorted(program, key=furthest.index):
    index += (waypoints.index(colour) - index - 1) % len(waypoints) + 1
print("answer 2:", index)
