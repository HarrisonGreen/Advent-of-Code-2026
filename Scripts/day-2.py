with open("Data/day-2.txt", "r") as f:
    for line in f:
        instructions = line

pos = 0
waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

for char in instructions:
    if waypoints[char] <= pos % 6:
        pos += 6
    pos += waypoints[char] - (pos % 6)

print(f"Part one: {pos}")

pos = 0
count = dict()

for char in instructions:
    count[char] = count.get(char, 0) + 1

for char in ["r", "v", "b", "g", "y", "o"]:
    c = count.get(char, 0)

    if c > 0:
        if waypoints[char] <= pos % 6:
            pos += 6
        pos += waypoints[char] - (pos % 6)

        if c > 1:
            pos += 6 * (c - 1)

print(f"Part two: {pos}")
