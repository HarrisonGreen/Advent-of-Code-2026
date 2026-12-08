import numpy as np

instructions = []

# Read all connections
with open("Data/day-6.txt", "r") as f:
    for line in f:
        line = line.strip()
        line = line.split("-")
        line[1] = line[1].split(",")
        for light in line[1]:
            instructions.append((int(line[0]), int(light)))

# Complete dictionary of connections
lights = {}
for ins in instructions:
    lights[ins[0]] = lights.get(ins[0], []) + [ins[1]]
    lights[ins[1]] = lights.get(ins[1], []) + [ins[0]]

# Calculate dimensions of airfield
dim = int(np.sqrt(len(lights.keys())))

# Find a corner
for light, conns in lights.items():
    if len(conns) == 2:
        break

positions = {(0, 0): light, (0, 1): conns[0]}
used = {light, conns[0]}

# Fill in top row
for i in range(2, dim - 1):
    conns = lights[positions[(0, i - 1)]]
    if len(lights[conns[0]]) == 3 and conns[0] not in used:
        positions[(0, i)] = conns[0]
        used.add(conns[0])
    elif len(lights[conns[1]]) == 3 and conns[1] not in used:
        positions[(0, i)] = conns[1]
        used.add(conns[1])
    else:
        positions[(0, i)] = conns[2]
        used.add(conns[2])

# Fill in top corner
conns = lights[positions[(0, dim - 2)]]
if len(lights[conns[0]]) == 2:
    positions[(0, dim - 1)] = conns[0]
    used.add(conns[0])
elif len(lights[conns[1]]) == 2:
    positions[(0, dim - 1)] = conns[1]
    used.add(conns[1])
else:
    positions[(0, dim - 1)] = conns[2]
    used.add(conns[2])

# Fill down
for i in range(1, dim):
    for j in range(dim):
        conns = lights[positions[(i - 1, j)]]

        for conn in conns:
            if conn not in used:
                break

        positions[(i, j)] = conn
        used.add(conn)

print(f"Part one: {positions[(dim // 2, dim // 2)]}")

# Translate to get light 1 in correct position
for pos, light in positions.items():
    if light == 1:
        break

x_diff = 47 - pos[0]
y_diff = 30 - pos[1]

new_positions = {}

for pos, light in positions.items():
    new_positions[(pos[0] + x_diff, pos[1] + y_diff)] = light

    if light == 2026:
        print(f"Part two: {(pos[0] + x_diff, pos[1] + y_diff)}")
