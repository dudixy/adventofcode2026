import copy

filename = "2_input.txt"
with open(filename) as file:
    program = file.read().rstrip()

waypoint_base = "roygbv"
N = len(waypoint_base)

positions = {c: i for i, c in enumerate(waypoint_base)}

counts = {}
for i in range(len(program)):
    c = program[i]
    counts[c] = counts.get(c, 0) + 1
counts = {c: counts.get(c, 0) for c in waypoint_base}
print(counts)


def next_target(current, available_targets):
    furthest_distance = 0
    for target in waypoint_base:
        if target in available_targets:
            distance = (positions[target] - positions[current] - 1) % N + 1
            if distance > furthest_distance:
                furthest_distance = distance
                furthest_target = target
    return furthest_target, furthest_distance


i = 0
steps = 0
current = "r"
available_targets = copy.deepcopy(waypoint_base)
while i < len(program):
    target, distance = next_target(current, available_targets)
    steps += distance + N * (counts[target] - 1)
    # print(i, target, distance, steps)

    i += counts[target]
    current = target
    available_targets = available_targets.replace(target, "")

print(f"Steps = {steps}")
