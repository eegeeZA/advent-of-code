from collections import Counter
from math import prod
from pathlib import Path

try:
    containers = Path("inputs/day01.txt").read_text()
except FileNotFoundError:
    containers = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""[1:]
containers = Counter(containers.splitlines()).most_common()

print("answer 1:", prod(int(container) for container, _ in containers[:3]))
print("answer 2:", prod(int(container) for container, _ in containers[-3:]))
