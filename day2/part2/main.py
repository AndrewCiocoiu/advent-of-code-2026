commands = list(open("input.txt").readline().strip())

colors = {}
colors["r"] = 0
colors["o"] = 1
colors["y"] = 2
colors["g"] = 3
colors["b"] = 4
colors["v"] = 5
present_color = "r"

red_count = 0
for i, c in enumerate(commands):
    if c == "r":
        commands[i], commands[red_count] = commands[red_count], commands[i]
        red_count += 1

red = commands[:red_count]
rest = commands[red_count:]

rest.sort(key=lambda color: colors[color], reverse=True)

final = red + rest

distance = 0
for command in final:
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