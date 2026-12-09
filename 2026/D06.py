import math
from collections import defaultdict

import Examples.D06 as ex
from get_data import get_input_data

raw_data = get_input_data(6)
# raw_data = ex.P1
all_lights: defaultdict[str, set[str]] = defaultdict(set)
for light_connections in raw_data:
    light, connections = light_connections.split("-")
    connections = connections.split(",")
    all_lights[light].update(connections)
    for connected_light in connections:
        all_lights[connected_light].add(light)

# grid is square
size = int(math.sqrt(len(all_lights)))
untangled: set[str] = set()
untangle_order = []
grid = [[""] * size for _ in range(size)]

layer = 0

while len(untangled) < len(all_lights):
    r, c = layer, layer
    dr, dc = -1, 0
    layer_lights = {
        light: connections - untangled
        for light, connections in all_lights.items()
        if light not in untangled and len(connections - untangled) < 4
    }
    tangled = set(layer_lights.keys())
    lights = layer_lights
    while len(tangled) > 0:
        min_connections = min([len(connections) for connections in lights.values()])
        potential_lights = [light for light, connections in lights.items() if len(connections) == min_connections]
        if layer == 0 or len(potential_lights) == 1:
            light = potential_lights[0]
        else:
            light = [
                light for light in potential_lights if len({grid[r][c - 1], grid[r - 1][c]} - all_lights[light]) == 0
            ][0]
        untangled.add(light)
        untangle_order.append(light)
        tangled.remove(light)
        grid[r][c] = light

        if len(layer_lights[light]) == 2:
            if (dr, dc) == (0, 1):
                dr, dc = 1, 0
            elif (dr, dc) == (1, 0):
                defining_size = False
                dr, dc = 0, -1
            elif (dr, dc) == (0, -1):
                dr, dc = -1, 0
            elif (dr, dc) == (-1, 0):
                dr, dc = 0, 1
        r += dr
        c += dc
        lights = {
            connected_light: layer_lights[connected_light] - untangled
            for connected_light in layer_lights[light]
            if connected_light in tangled
        }
    layer += 1
print(f"P1: Centre ID:  {untangle_order[-1]}")


def find_coord(light_id, grid):
    for r, row in enumerate(grid):
        for c, light in enumerate(row):
            if light == light_id:
                # Worked out by hand
                return ((-r + 60), (-c + 66))


light_1 = find_coord("1", grid)
light_2 = find_coord("2", grid)
light_3 = find_coord("3", grid)
light_2026 = find_coord("2026", grid)

print("P2 2026 at", light_2026)
