with open("input.txt", "r") as fd:
    lines = [line.rstrip() for line in fd]

starting_number = 50
total_0 = 0

for line in lines:
    direction = line[0]
    steps = int(line[1:])

    if direction == "R":
        starting_number = (starting_number + steps) % 100
    elif direction == "L":
        starting_number = (starting_number - steps) % 100

    if starting_number == 0:
        total_0 += 1

print(total_0)
