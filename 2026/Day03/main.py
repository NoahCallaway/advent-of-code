from operator import is_

file_path = "data.txt"

data = open(file_path).read().splitlines()

tree = "#"


def is_tree(i, j):
    return data[i][j] == tree


def find_tree_squares(i, j):
    i_to_end = len(data) - i
    j_to_end = len(data[0]) - j

    min_to_end = min(i_to_end, j_to_end)

    trees_found = 0

    for k in range(1, min_to_end):
        search_locations = [(i + k, j), (i, j + k), (i + k, j + k)]
        matches = [is_tree(x, y) for x, y in search_locations]
        if all(matches):
            trees_found += 1
    return trees_found


def part1():
    total_trees = 0
    for i, line in enumerate(data):
        for j, char in enumerate(line):
            if is_tree(i, j):
                total_trees += find_tree_squares(i, j)
    print(f"Part 1: {total_trees}")


part1()
