def parse_input(s: str):
    file = open(s, "r")
    content = file.read()


def solve_silver(s: str):
    _ = parse_input(s)


def solve_gold(s: str):
    _ = parse_input(s)


print(f"[SILVER] {solve_silver("example.txt")}")
print(f"[GOLD] {solve_gold("example.txt")}")
