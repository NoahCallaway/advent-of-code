file_path = "data.txt"

lines = [int(l.strip()) for l in open(file_path).readlines()]

counters = {}
for l in lines:
    counters[l] = counters.get(l, 0) + 1

ordered_by_count = sorted(counters.items(), key=lambda x: x[1], reverse=True)

most_common = ordered_by_count[:3]
least_common = ordered_by_count[-3:]

part1 = 1
for value, count in most_common:
    part1 *= value
print(f"Part 1: {part1}")

part2 = 1
for value, count in least_common:
    part2 *= value
print(f"Part 2: {part2}")
