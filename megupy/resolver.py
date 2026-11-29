import requests

from .colors import *


def walk(data, path="", colors=False, values=True):
    final_list = []

    def walkt(data, path=""):
        if isinstance(data, dict):
            for key, value in data.items():
                current_path = f"{path}.{key}" if path else key

                if isinstance(value, (dict, list)):
                    walkt(value, current_path)
                else:
                    thing_type = (
                        str(type(value)).replace("<class '", "").replace("'>", "")
                    )
                    if values:
                        final = f"{current_path} &%!=!%& {thing_type if not colors else resolve_type(thing_type)}:{value}"
                    else:
                        final = f"{current_path} &%!=!%& {thing_type if not colors else resolve_type(thing_type)}"
                    final_list.append(final)

        elif isinstance(data, list):
            for index, item in enumerate(data):
                current_path = f"{path}[{index}]"
                walkt(item, current_path)

    walkt(data, path)
    return final_list


def print_walk(data):
    biggest = 0
    biggest_space = 0
    biggest_space_item = ""

    items = []

    for item in data:
        size = len(item)
        if size > biggest:
            biggest = size

    for item in data:
        splitted = item.split("&%!=!%&")
        space = biggest - (len(splitted[0]) + len(splitted[1]))
        if space > biggest_space:
            biggest_space = space
            biggest_space_item = item

    for item in data:
        splitted = item.split("&%!=!%&")
        default_space = " " * ((biggest - (len(splitted[0]) + len(splitted[1]))))
        excending = " " * (
            biggest_space
            + len((biggest_space_item.split("&%!=!%&")[0]))
            - (len(default_space) + len(splitted[0]))
        )
        one_item = f"| {splitted[0]} {default_space + excending} |{splitted[1]}"
        items.append(one_item)

    # Second logic, for printing

    biggest_item_in_items = 0
    for thing in items:
        size = len(thing)
        if size > biggest_item_in_items:
            biggest_item_in_items = size

    print("+" + "-" * (biggest_item_in_items - 13) + "+")
    for thing in items:
        print(thing + " " * (biggest_item_in_items - len(thing)) + " |")
    print("+" + "-" * (biggest_item_in_items - 13) + "+")
