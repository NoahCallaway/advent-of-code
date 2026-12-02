from collections import Counter

program = open("data.txt").read().strip()

waypoint_pointer = 0
waypoints = "roygbv"
waypoint_len = len(waypoints)

distance = 0


def calc_distance_to_target(current, target):
    if current == target:
        return waypoint_len
    c_idx = waypoints.index(current)
    t_idx = waypoints.index(target)
    return (t_idx - c_idx) % waypoint_len


def part1(program):
    pos = "r"
    distance = 0

    for target in program:
        distance += calc_distance_to_target(pos, target)
        pos = target

    print(f"Part 1: {distance}")


def part2(program):
    pos = "r"
    distance = 0

    instruction_counter = Counter(program)
    for target in "rvbgyo":
        count = instruction_counter[target]
        if count > 0:
            distance += calc_distance_to_target(pos, target)
            distance += (count - 1) * waypoint_len
            pos = target

    print(f"Part 2: {distance}")


part1(program)
part2(program)
