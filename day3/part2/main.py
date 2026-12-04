tree_map = []
with open("input.txt") as f:
    for l in f:
        if l.strip(): 
            tree_map.append(list(l.strip()))

rows = len(tree_map)
cols = len(tree_map[0]) if rows > 0 else 0

def in_bounds(r, c):
    return 0 <= r < rows and 0 <= c < cols and tree_map[r][c] == "#"

def count_valid(r, c):
    found = 0
    for dx in range(1, rows):
        for dy in range(0, cols):
            p2 = (r + dx, c + dy)
            p3 = (r + dx - dy, c + dy + dx)
            p4 = (r - dy, c + dx)
            
            if in_bounds(*p2) and in_bounds(*p3) and in_bounds(*p4):
                found += 1
    return found

count = 0
for r in range(rows):
    for c in range(cols):
        if tree_map[r][c] == "#":
            count += count_valid(r, c)

print(count)
