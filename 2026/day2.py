from functools import cmp_to_key

distances = [
    # r  o  y  g  b  v
    [6, 1, 2, 3, 4, 5],  # r
    [5, 6, 1, 2, 3, 4],  # o
    [4, 5, 6, 1, 2, 3],  # y
    [3, 4, 5, 6, 1, 2],  # g
    [2, 3, 4, 5, 6, 1],  # b
    [1, 2, 3, 4, 5, 6],  # v
]

indices = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
longest_order = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}

def find_distance(waypoints: list[str]) -> int:
    current_waypoint_idx, distance = 0, 0
    for next_waypoint in waypoints:
        next_waypoint_idx = indices[next_waypoint]
        distance += distances[current_waypoint_idx][next_waypoint_idx]
        current_waypoint_idx = next_waypoint_idx

    return distance

def compare(a, b):
    if longest_order[a] < longest_order[b]:
        return -1
    return 1

def longest_route(waypoints: list[str]) -> int:
    return find_distance(sorted(waypoints, key=cmp_to_key(compare)))

if __name__ == "__main__":
    with open("day2.txt") as file:
        program = list(file.read())

    raw_distance = find_distance(program)
    max_distance = longest_route(program)

    print(f"Original route: {raw_distance} | Max distance: {max_distance}")
