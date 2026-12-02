program = open("data.txt").read().strip()

waypoint_pointer = 0
waypoints = ["r", "o", "y", "g", "b", "v"]

distance = 0


def calc_distance_to_target(current, target):
    for i in range(current + 1, current + len(waypoints) + 1):
        index_to_assess = i % len(waypoints)
        if waypoints[index_to_assess] == target:
            return i - current


for target in program:
    distance_to_next = calc_distance_to_target(waypoint_pointer, target)
    distance += distance_to_next
    waypoint_pointer = (waypoint_pointer + distance_to_next) % len(waypoints)

print(f"Part 1: {distance}")
