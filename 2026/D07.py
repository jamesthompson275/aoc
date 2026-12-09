from collections import defaultdict

import Examples.D07 as ex
from get_data import get_input_data

raw_data = get_input_data(7)
# raw_data = ex.P1


remaining = set(raw_data)
locations: dict[str, tuple[int, int]] = dict()


def locate_simple(locations, remaining):
    remaining_count = 0

    while remaining_count != len(remaining):
        remaining_count = len(remaining)
        print(remaining_count)
        for full_instruction in remaining.copy():
            location_1, instruction = full_instruction.split(" is ")
            if "at" in instruction:
                x, y = map(int, instruction.split("at")[-1].split(","))
                locations[location_1] = (x, y)
                remaining.remove(full_instruction)

            elif "from" in instruction:
                deltas, location_2 = instruction.split(" from ")
                dx, dy = map(int, deltas.split(","))
                if location_2 in locations:
                    source_location = locations[location_2]
                    locations[location_1] = (source_location[0] + dx, source_location[1] + dy)
                    remaining.remove(full_instruction)
                elif location_1 in locations:
                    source_location = locations[location_1]
                    locations[location_2] = (source_location[0] - dx, source_location[1] - dy)
                    remaining.remove(full_instruction)

            elif "between" in instruction:
                location_2, location_3 = instruction.removeprefix("between ").split(" and ")
                if location_2 in locations and location_3 in locations:
                    x = (locations[location_2][0] + locations[location_3][0]) // 2
                    y = (locations[location_2][1] + locations[location_3][1]) // 2
                    locations[location_1] = (x, y)
                    remaining.remove(full_instruction)
                elif location_1 in locations and location_2 in locations:
                    x = (locations[location_1][0] - locations[location_2][0]) * 2 + locations[location_2][0]
                    y = (locations[location_1][1] - locations[location_2][1]) * 2 + locations[location_2][1]
                    locations[location_3] = (x, y)
                    remaining.remove(full_instruction)
                elif location_1 in locations and location_3 in locations:
                    x = (locations[location_1][0] - locations[location_3][0]) * 2 + locations[location_3][0]
                    y = (locations[location_1][1] - locations[location_3][1]) * 2 + locations[location_3][1]
                    locations[location_2] = (x, y)
                    remaining.remove(full_instruction)


locate_simple(locations, remaining)
print(f"P1 Shovel is at {locations["SHOVEL"]}")


if "X" in locations:
    print("X FOUND!")


all_locations = set()
for full_instruction in raw_data:
    location_1, instruction = full_instruction.split(" is ")
    all_locations.add(location_1)
    if "from" in instruction:
        deltas, location_2 = instruction.split(" from ")
        all_locations.add(location_2)
    elif "between" in instruction:
        location_2, location_3 = instruction.removeprefix("between ").split(" and ")
        all_locations.update([location_2, location_3])

print(len(all_locations), len(raw_data))
