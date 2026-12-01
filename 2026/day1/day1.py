from collections import Counter


def parse_input(s: str):
    file = open(s, "r")
    content = file.read().splitlines()
    ids = []
    for line in content:
        ids.append(int(line))
    return ids


def solve_silver(s: str):
    ids = parse_input(s)
    counts = Counter(ids)
    order = sorted(counts.items(), key=lambda x: -x[1])

    res = 1
    for i in range(3):
        res *= order[i][0]

    print(f"[SILVER] {res}")


def solve_gold(s: str):
    ids = parse_input(s)
    counts = Counter(ids)
    order = sorted(counts.items(), key=lambda x: x[1])

    res = 1
    for i in range(3):
        res *= order[i][0]

    print(f"[GOLD] {res}")


solve_silver("input.txt")
solve_gold("input.txt")
