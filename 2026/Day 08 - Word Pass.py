import re
from math import isqrt
from pathlib import Path

try:
    instructions = Path("inputs/day08.txt").read_text()
except FileNotFoundError:
    instructions = """
Seed: abcde
Password start: 60
Password length: 8
"""[1:]

seed, start, length = re.findall(r": (\w+)", instructions)
start, length = int(start), int(length)

letters = list(seed)
step = 1
while len(letters) < start - 1 + length:
    first = step - 1
    letters += letters[first: first + step][::-1]
    step += 1
print("answer 1:", "".join(letters[start - 1: start - 1 + length]))

start += 100000000000000
password = ""
for position in range(start - 1, start - 1 + length):
    while position >= len(seed):
        distance = position - len(seed)
        step = isqrt(2 * distance)
        while step * (step + 1) // 2 <= distance:
            step += 1
        offset = distance - step * (step - 1) // 2
        first = step - 1
        position = first + step - 1 - offset
    password += seed[position]
print("answer 2:", password)
