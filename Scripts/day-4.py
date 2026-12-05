barcodes = dict()

with open("Data/day-4.txt", "r") as f:
    for i, line in enumerate(f):
        line = line.strip()
        barcodes[i] = dict()

        for j, char in enumerate(line):
            if char == "?":
                continue

            barcodes[i][j] = char

def fewest_instructions(barcode):
    if len(barcode) <= 1:
        return 1

    l = 0
    while True:
        l += 1

        tmp = dict()
        for k, v in barcode.items():
            tmp[k % l] = tmp.get(k % l, set()).union(v)

        m = max(len(v) for v in tmp.values())
        if m == 1:
            return l

total = 0
for i, barcode in barcodes.items():
    total += fewest_instructions(barcode)

print(f"Part one: {total}")

long_barcode = dict()

with open("Data/day-4.txt", "r") as f:
    i = -1
    for line in f:
        line = line.strip()

        for char in line:
            i += 1
            if char == "?":
                continue

            long_barcode[i] = char

print(f"Part two: {fewest_instructions(long_barcode)}")
