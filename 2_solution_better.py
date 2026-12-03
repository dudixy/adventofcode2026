filename = "2_input.txt"
waypoint_base = "oygbvr"

with open(filename) as file:
    program = file.read().rstrip()

waypoints = waypoint_base
steps = 0
for c in program:
    i = 0
    while i < len(waypoints):
        if waypoints[i] == c:
            steps += i + 1
            # Remove the waypoints we passed
            waypoints = waypoints[i + 1 :]
            # Add enough waypoints to ensure we can find the next colour
            if len(waypoints) < len(waypoint_base):
                waypoints += waypoint_base
            break
        else:
            i += 1
print(f"Program: {program}: steps = {steps}")
