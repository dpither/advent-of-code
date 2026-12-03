def parse_input(s: str):
    file = open(s, "r")
    content = file.read().splitlines()
    return content


def solve_silver(s: str):
    grid = parse_input(s)
    l = len(grid)
    count = 0

    for d in range(1, l):
        for r in range(l - d):
            for c in range(l - d):
                if (
                    grid[r][c] == "#"
                    and grid[r][c + d] == "#"
                    and grid[r + d][c] == "#"
                    and grid[r + d][c + d] == "#"
                ):
                    count += 1

    print(f"[SILVER] {count}")


def solve_gold(s: str):
    grid = parse_input(s)
    l = len(grid)
    count = 0

    for d in range(1, l):
        for r in range(l - d):
            for c in range(l - d):
                for rot in range(d):
                    if (
                        grid[r][c + rot] == "#"
                        and grid[r + rot][c + d] == "#"
                        and grid[r + d - rot][c] == "#"
                        and grid[r + d][c + d - rot] == "#"
                    ):
                        count += 1

    print(f"[GOLD] {count}")


solve_silver("input.txt")
solve_gold("input.txt")
