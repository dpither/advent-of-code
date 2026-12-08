from collections import defaultdict
from bisect import bisect_left


def parse_input(s: str):
    file = open(s, "r")
    content = file.read().splitlines()
    seed = content[0].split(" ")[-1]
    start = int(content[1].split(" ")[-1])
    length = int(content[2].split(" ")[-1])

    return seed, start, length


def solve_p1(s: str):
    seed, start, length = parse_input(s)

    def step(s: str, i: int) -> str:
        add = s[i : i + i + 1]
        s += add[::-1]
        return s

    curr = seed
    i = 0
    while len(curr) < start + length:
        curr = step(curr, i)
        i += 1
    return curr[start - 1 : start + length - 1]


def solve_p2(s: str):
    seed, start, length = parse_input(s)
    start += 100000000000000

    cache = defaultdict(str)
    i = 2
    iteration_size = [len(seed)]
    while iteration_size[-1] < start + length:
        iteration_size.append(iteration_size[-1] + i)
        i += 1

    def get_letter(i: int) -> str:
        if i < len(seed):
            return seed[i]
        if i in cache:
            return cache[i]
        iteration = bisect_left(iteration_size, i)
        delta = iteration_size[iteration] - i
        cache[i] = get_letter(iteration + delta)
        return cache[i]

    password = ""
    for i in range(start - 1, start + length - 1):
        password += get_letter(i)
    return password


print(f"[PART 1] {solve_p1("input.txt")}")
print(f"[PART 2] {solve_p2("input.txt")}")
