count = dict()

with open("Data/day-1.txt", "r") as f:
    for line in f:
        line = int(line)
        count[line] = count.get(line, 0) + 1

indices = []

for n in range(3):
    m = max(count.values())

    for k in count.keys():
        if count[k] == m:
            indices.append(k)
            break

    count.pop(k)

p = 1
for i in indices:
    p *= i

print(f"Part one: {p}")

indices = []

for n in range(3):
    m = min(count.values())

    for k in count.keys():
        if count[k] == m:
            indices.append(k)
            break

    count.pop(k)

p = 1
for i in indices:
    p *= i

print(f"Part two: {p}")
