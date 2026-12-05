from collections import deque


def parse_input(s: str):
    file = open(s, "r")
    content = file.read()
    buttons = content.split(" ")
    for i in range(len(buttons)):
        buttons[i] = buttons[i].strip()
        buttons[i] = buttons[i][1:-1]
    return buttons


def solve_silver(s: str):
    buttons = parse_input(s)

    def press(curr: int, button: str) -> int:
        if button[0] == "*":
            return curr * int(button[1:])
        if button[0] == "/":
            return curr // int(button[1:])
        if button == "bksp":
            return curr // 10
        if button == "oct":
            return int(oct(curr)[2:])
        if "->" in button:
            target = button[0]
            goal = button[-1]
            return int(str(curr).replace(target, goal))
        return int(str(curr) + button)

    numbers = set([0])
    prev = set([0])
    for _ in range(3):
        nxt = set()
        for curr in prev:
            for button in buttons:
                new = press(curr, button)
                nxt.add(new)
                numbers.add(new)
        prev = nxt

    return sum(numbers)


def solve_gold(s: str):
    buttons = parse_input(s)

    def press(curr: int, button: str) -> int:
        if button[0] == "*":
            return curr * int(button[1:])
        if button[0] == "/":
            return curr // int(button[1:])
        if button == "bksp":
            return curr // 10
        if button == "oct":
            return int(oct(curr)[2:])
        if "->" in button:
            target = button[0]
            goal = button[-1]
            return int(str(curr).replace(target, goal))
        return int(str(curr) + button)

    numbers = set()
    vals = deque([0])

    while vals:
        curr = vals.popleft()
        for button in buttons:
            new = press(curr, button)
            if new > 9999 or new in numbers:
                continue
            vals.append(new)
            numbers.add(new)

    return sum(numbers)


print(f"[SILVER] {solve_silver("input.txt")}")
print(f"[GOLD] {solve_gold("input.txt")}")
