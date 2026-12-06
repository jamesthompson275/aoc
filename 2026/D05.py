from itertools import product

import Examples.D05 as ex
from get_data import get_input_data

raw_data = get_input_data(5)
# raw_data = ex.P1

buttons = raw_data[0].replace("[", "").replace("]", "").split(" ")


def prevent_overflow(value, new_value):
    return new_value if len(str(new_value)) < 5 else value


def generate_mutator(button: str):
    if button.isdigit():
        return lambda value: prevent_overflow(value, int(str(value) + button))
    if button.startswith("*"):
        number = int(button[1:])
        return lambda value: prevent_overflow(value, value * number)
    if button.startswith("/"):
        number = int(button[1:])
        return lambda value: prevent_overflow(value, value // number)
    if "->" in button:
        a, b = button.split("->")
        return lambda value: prevent_overflow(value, int(str(value).replace(a, b)))
    if button == "oct":
        return lambda value: prevent_overflow(value, int(f"{value:o}"))
    if button == "bksp":
        return lambda value: prevent_overflow(value, int(str(value)[:-1] or 0))

    raise ValueError(f"Unsupported button: {button}")


button_actions = [generate_mutator(button) for button in buttons]

p1_possible_values = set()
for i in range(1, 4):
    for presses in product(button_actions, repeat=i):
        value = 0
        for press in presses:
            value = press(value)
        p1_possible_values.add(value)
print(f"P1 total: {sum(p1_possible_values)}")

p2_possible_values = {0}
previous = 0
while previous != len(p2_possible_values):
    previous = len(p2_possible_values)
    for action in button_actions:
        for value in p2_possible_values.copy():
            p2_possible_values.add(action(value))
print(f"P2 total: {sum(p2_possible_values)}")
