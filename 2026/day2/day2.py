from collections import Counter


def parse_input(s: str):
    file = open(s, "r")
    content = file.read()
    return content


def solve_silver(s: str):
    sequence = parse_input(s)

    color2pos = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    curr = 0
    dist = 0

    for pos in sequence:
        target = color2pos[pos]
        if target > curr:
            dist += target - curr
        else:
            dist += 5 - curr + target + 1
        curr = target

    print(f"[SILVER] {dist}")


def solve_gold(s: str):
    sequence = parse_input(s)
    freq = Counter(sequence)

    color2pos = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    def getNext(curr: number) -> number:
        furthest = -1
        nxt = ""
        for key in freq.keys():
            if freq[key] <= 0:
                continue
            target = color2pos[key]
            dist = 5 - curr + target + 1
            if target > curr:
                dist = target - curr
            if dist > furthest:
                nxt = key
                furthest = dist
        freq[nxt] -= 1
        return (color2pos[nxt], furthest)

    curr = 0
    total = 0

    for _ in range(len(sequence)):
        nxt, dist = getNext(curr)
        total += dist
        curr = nxt

    print(f"[GOLD] {total}")


solve_silver("input.txt")
solve_gold("input.txt")
