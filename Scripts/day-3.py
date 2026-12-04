trees = []

with open("Data/day-3.txt", "r") as f:
    for i, line in enumerate(f):
        line = line.strip()

        for j, char in enumerate(line):
            if char == "#":
                trees.append((i, j))

dim = len(line)
squares = 0

for tree in trees:
    m = max(dim - tree[0], dim - tree[1])

    for k in range(1, m):
        if (tree[0], tree[1] + k) in trees and (tree[0] + k, tree[1]) in trees and (tree[0] + k, tree[1] + k) in trees:
            squares += 1

print(f"Part one : {squares}")

squares = 0

for i in range(len(trees) - 1):
    for j in range(i + 1, len(trees)):

        if trees[j][1] <= trees[i][1]:
            continue

        x_diff = trees[j][1] - trees[i][1]
        y_diff = trees[j][0] - trees[i][0]

        corner_one = (trees[i][0] + x_diff, trees[i][1] - y_diff)
        corner_two = (trees[j][0] + x_diff, trees[j][1] - y_diff)

        if corner_one in trees and corner_two in trees:
            squares += 1

print(f"Part two: {squares}")
