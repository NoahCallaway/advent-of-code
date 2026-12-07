import math
from itertools import product

with open("data.txt") as f:
    buttons = f.read().replace("[", "").replace("]", "").split(" ")


def append(display, button):
    if display == "0":
        return button
    else:
        return display + button


def multiply(display, button):
    return str(int(display) * int(button))


def divide(display, button):
    return str(math.floor(int(display) / int(button)))


def replave(display, button):
    source, target = button.split("->")
    return display.replace(source, target)


def octal(display):
    return str(oct(int(display)))[2:]


def bksp(display):
    return display[:-1] if len(display) > 1 else "0"


def press_button(display, button):
    if button.isdigit():
        return append(display, button)
    elif button.startswith("*"):
        return multiply(display, button[1:])
    elif button.startswith("/"):
        return divide(display, button[1:])
    elif "->" in button:
        return replave(display, button)
    elif button == "oct":
        return octal(display)
    elif button == "bksp":
        return bksp(display)


def part1():
    all_presses = []
    for repeat in range(1, 4):
        all_presses.extend(product(buttons, repeat=repeat))

    found_numbers = set()

    for presses in all_presses:
        display = "0"
        for button in presses:
            display = press_button(display, button)

        found_numbers.add(int(display))

    return sum(found_numbers)


print(f"Part 1: {part1()}")


def part2():
    found_numbers = set()
    to_do = ["0"]

    while len(to_do) > 0:
        display = to_do.pop()
        found_numbers.add(int(display))

        for button in buttons:
            new_display = press_button(display, button)
            if len(new_display) > 4:  # Limit the length of the display
                continue
            if new_display not in to_do and int(new_display) not in found_numbers:
                to_do.append(new_display)

    return sum(found_numbers)


print(f"Part 2: {part2()}")
