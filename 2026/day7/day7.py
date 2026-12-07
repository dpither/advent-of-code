from collections import defaultdict, deque
from z3 import *


def parse_input(s: str):
    file = open(s, "r")
    content = file.read().splitlines()
    instructions = []

    for line in content:
        instructions.append(line.split(" "))

    return instructions


def solve_p1(s: str):
    instructions = parse_input(s)
    lookup = defaultdict(list)

    for instruction in instructions:
        lookup[instruction[0]] = instruction[2:]

    def get_coords(location: str) -> [int, int]:
        instruction = lookup[location]

        if instruction[0] == "at":
            x, y = instruction[1].split(",")
            return [int(x), int(y)]

        if instruction[0] == "between":
            location_1 = get_coords(instruction[1])
            location_2 = get_coords(instruction[3])
            return [
                (location_1[0] + location_2[0]) // 2,
                (location_1[1] + location_2[1]) // 2,
            ]

        dx, dy = instruction[0].split(",")
        location_1 = get_coords(instruction[2])
        return [location_1[0] + int(dx), location_1[1] + int(dy)]

    coordinates = get_coords("SHOVEL")
    return f"{coordinates[0]},{coordinates[1]}"


def solve_p2(s: str):
    instructions = parse_input(s)
    n = len(instructions)
    s = Solver()
    variables = {}

    def get_vars(location: str):
        if location not in variables:
            variables[location] = [Real(f"{location}_x"), Real(f"{location}_y")]
        return variables[location]

    for instruction in instructions:
        loc_a = instruction[0]
        loc_a_x, loc_a_y = get_vars(loc_a)
        if instruction[2] == "at":
            x, y = map(int, instruction[3].split(","))
            s.add(loc_a_x == x, loc_a_y == y)
        elif instruction[3] == "from":
            loc_b = instruction[4]
            loc_b_x, loc_b_y = get_vars(loc_b)
            dx, dy = map(int, instruction[2].split(","))
            s.add(loc_a_x == loc_b_x + dx, loc_a_y == loc_b_y + dy)
        else:
            loc_b = instruction[3]
            loc_c = instruction[5]
            loc_b_x, loc_b_y = get_vars(loc_b)
            loc_c_x, loc_c_y = get_vars(loc_c)
            s.add(
                (loc_a_x == (loc_b_x + loc_c_x) / 2), loc_a_y == (loc_b_y + loc_c_y) / 2
            )

    m = s.model()
    X_x, X_y = get_vars("X")
    return f"{m[X_x]},{m[X_y]}"


print(f"[PART 1] {solve_p1("input.txt")}")
print(f"[PART 2] {solve_p2("input.txt")}")
