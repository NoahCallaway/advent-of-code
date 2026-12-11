to_solve = [line.strip() for line in open("data.txt")]
solved = {}


def get_ords(coords_str):
    return tuple(int(i) for i in coords_str.split(","))


def get_midpoint(ord1, ord2):
    x1, y1 = ord1
    x2, y2 = ord2

    return ((x1 + x2) // 2, (y1 + y2) // 2)


while "SHOVEL" not in solved:
    for line in to_solve:
        parts = line.split()
        if "is at" in line:
            solved[parts[0]] = get_ords(parts[-1])
            to_solve.remove(line)
        elif "from" in line:
            reference = parts[-1]
            if reference in solved:
                offset_x, offset_y = get_ords(parts[2])
                solved[parts[0]] = (
                    solved[reference][0] + offset_x,
                    solved[reference][1] + offset_y,
                )
                to_solve.remove(line)
        elif "is between" in line:
            ref1, ref2 = parts[3], parts[5]
            if ref1 in solved and ref2 in solved:
                solved[parts[0]] = get_midpoint(solved[ref1], solved[ref2])
                to_solve.remove(line)


print(f"Part 1: {solved['SHOVEL']}")
