filename = "2_input_test.txt"
waypoint_base = "roygbv"

with open(filename) as file:
    instructions = [line.rstrip() for line in file]

for program in instructions:
    # Inefficient, we create a potentially huge list
    waypoints = waypoint_base * len(program)
    waypoints = waypoints[1:]

    steps = 0
    for c in program:
        i = 0
        while i < len(waypoints):
            # print(f"Looking for {c}: {waypoints[i]}")
            if waypoints[i] == c:
                steps += i + 1
                # print(f"{c} found after {i+1} steps")

                # Remove the waypoints we passed
                waypoints = waypoints[i + 1 :]
                # print(waypoints)
                break
            else:
                i += 1
    print(f"Program: {program}: steps = {steps}")
