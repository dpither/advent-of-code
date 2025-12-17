def solve_silver(s: str):
    file = open(s, "r")
    content = file.read().split("\n\n")
    shapes = {}
    for line in content[:-1]:
        arr = line.split("\n")
        shapes[int(arr[0][:-1])] = sum([row.count("#") for row in arr[1:]])

    count = 0

    for case in content[-1].splitlines():
        case = case.split(" ")
        width, height = [int(dim) for dim in case[0][:-1].split("x")]
        tiles = 0
        for i in range(len(case[1:])):
            num_shapes = int(case[1:][i])
            tiles += shapes[i] * num_shapes

        if tiles < width * height:
            count += 1

    print(f"[SILVER] {count}")


def solve_gold(s: str):
    # _ = parse_input(s)

    print(f"[GOLD] ")


solve_silver("input.txt")
