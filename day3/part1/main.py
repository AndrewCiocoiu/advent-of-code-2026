tree_map = []

def valid(i, j, sq_size):
    return i + sq_size < len(tree_map) and j + sq_size < len(tree_map[0])


with open("input.txt") as f:
    for l in f:
        tree_map.append(list(l.strip()))

count = 0

for sq_size in range(1, min(len(tree_map), len(tree_map[0]))):
    for i in range(len(tree_map)):
        for j in range(len(tree_map[0])):
            if valid(i, j, sq_size) and tree_map[i][j] == "#" and tree_map[i + sq_size][j] == "#" and tree_map[i][j + sq_size] == "#" and tree_map[i + sq_size][j + sq_size] == "#":
                count += 1

print(count)