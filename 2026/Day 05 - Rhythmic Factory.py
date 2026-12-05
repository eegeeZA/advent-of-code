from pathlib import Path
from re import findall

try:
    program = Path("inputs/day05.txt").read_text().strip()
except FileNotFoundError:
    program = "[9] [*9] [/2] [1->9] [oct] [bksp]"

buttons = findall(r"\[(.*?)]", program)

seen = {0}
displays = {0}
presses = 0
while displays:
    presses += 1
    results = set()
    for display in displays:
        for button in buttons:
            if button.isdigit():
                value = int(f"{display}{button}")
            elif button.startswith("*"):
                value = display * int(button[1:])
            elif button.startswith("/"):
                value = display // int(button[1:])
            elif "->" in button:
                old, new = button.split("->")
                value = int(str(display).translate(str.maketrans(old, new)))
            elif button == "oct":
                value = int(f"{display:o}")
            else:
                value = int(str(display)[:-1] or 0)
            if len(str(value)) <= 4:
                results.add(value)
    displays = results - seen
    seen |= displays
    if presses == 3:
        print("answer 1:", sum(seen))
print("answer 2:", sum(seen))
