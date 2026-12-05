from functools import reduce
from itertools import product

with open("input.txt") as f:
    buttons_description = f.read()

buttons_list = buttons_description.split(" ")


def get_button_to_function_map(buttons: list[str]):
    buttons_function = {}

    for button in buttons:
        if button == "[bksp]":
            buttons_function[button] = lambda display: (
                "0" if len(display) == 1 else str(display)[:-1]
            )

        elif button == "[oct]":
            buttons_function[button] = lambda display: format(int(display), "o")

        elif "->" in button:
            a, b = button.split("->")
            a, b = a.lstrip("["), b.rstrip("]")
            buttons_function[button] = lambda display, a=a, b=b: display.replace(a, b)

        elif button.startswith("[*"):
            x = int(button.lstrip("[*").rstrip("]"))
            buttons_function[button] = lambda display, x=x: (
                str(int(display) * x) if display != "0" else "0"
            )

        elif button.startswith("[/"):
            y = int(button.lstrip("[/").rstrip("]"))
            buttons_function[button] = lambda display, y=y: str(int(display) // y)

        else:
            z: str = button.lstrip("[").rstrip("]")
            buttons_function[button] = lambda display, z=z: display + z if display != "0" else z

    return buttons_function


buttons_function_map = get_button_to_function_map(buttons_list)


# TASK 1
results = {0}

for press_count in range(1, 4):
    for functions in product(buttons_function_map.values(), repeat=press_count):
        result = reduce(lambda display, press: press(display), functions, "0")
        results.add(int(result))

print(sum(results))


# TASK 2
displays_to_check = ["0"]
seen = {"0"}

for display in displays_to_check:
    for press in buttons_function_map.values():
        next_display = press(display)

        if len(next_display) > 4 or next_display in seen:
            continue

        seen.add(next_display)
        displays_to_check.append(next_display)

print(sum({int(display) for display in seen}))
