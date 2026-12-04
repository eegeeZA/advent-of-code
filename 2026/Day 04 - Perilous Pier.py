from itertools import cycle, product
from pathlib import Path

try:
    barcodes = Path("inputs/day04.txt").read_text()
except FileNotFoundError:
    barcodes = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""[1:]
    barcodes = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""[1:]
barcodes = barcodes.splitlines()

instructions = 0
for barcode in barcodes:
    for length in range(1, len(barcode) + 1):
        choices = ["roygbv" if colour == "?" else colour for colour in barcode[:length]]
        for pattern in product(*choices):
            pairs = zip(barcode, cycle(pattern))
            if all(colour in ("?", expected) for colour, expected in pairs):
                break
        else:
            continue
        instructions += length
        break
print("answer 1:", instructions)

barcode = "".join(barcodes)
instructions = 0
for length in range(1, len(barcode) + 1):
    seen = {}
    for i, colour in enumerate(barcode):
        if colour == "?":
            continue
        first = seen.setdefault(i % length, colour)
        if colour != first:
            break
    else:
        instructions = length
        break
print("answer 2:", instructions)
