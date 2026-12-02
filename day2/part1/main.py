pattern = "roygbv"

commands = open("input.txt").readline().strip()

colors = {}
colors["r"] = 0
colors["o"] = 1
colors["y"] = 2
colors["g"] = 3
colors["b"] = 4
colors["v"] = 5
present_color = "r"


distance = 0

for command in commands:
    p = colors[present_color]
    c = colors[command]
    if c > p:
        distance += c - p
    elif c < p:
        distance += 5 - p + c + 1
    else:
        distance += 6

    present_color = command

print(distance)