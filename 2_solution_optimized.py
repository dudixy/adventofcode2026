filename = "2_input.txt"
with open(filename) as file:
    program = file.read().rstrip()

waypoint_base = "roygbv"
positions = {c: i for i, c in enumerate(waypoint_base)}

current = positions["r"]  # starting position
steps = 0
for c in program:
    target = positions[c]
    steps += (target - current - 1) % len(waypoint_base) + 1
    current = target

print(f"Program: {program}")
print(f"Steps: {steps}")
