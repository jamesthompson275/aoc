from get_data import get_input_data

raw_data = get_input_data(2)

program = raw_data[0]
# program = "obbvb"
# program = "roygbv"
# program = "vbgyor"
# program = "vvvvvv"
# Part Two Examples
# program = "rybryb"
# program = "vrvbvg"
# program = "groovyyoyo"
# program = "roygbvroygbvroygbv"

WAYPOINTS = "roygbv"


def get_char_indices(string):
    return {c: i for i, c in enumerate(string)}


def get_total_distance(program):
    waypoint_indices = get_char_indices(WAYPOINTS)
    total_distance = 0
    position = 0
    for waypoint in program:
        next_position = waypoint_indices[waypoint]
        distance = next_position - position
        forward_distance = distance if distance > 0 else distance + len(WAYPOINTS)
        total_distance += forward_distance
        position = next_position
    return total_distance


p1_total_distance = get_total_distance(program)
print(f"Part 1 Distance: {p1_total_distance}")

p2_waypoint_order = f"{WAYPOINTS[0]}{WAYPOINTS[:0:-1]}"
p2_waypoint_order_indices = get_char_indices(p2_waypoint_order)

p2_program = sorted(program, key=lambda waypoint: p2_waypoint_order_indices[waypoint])
p2_total_distance = get_total_distance(p2_program)
print(f"Part 2 Distance: {p2_total_distance}")

### Claude suggestion after my solution
p2_program = sorted(program, key=p2_waypoint_order.index)
