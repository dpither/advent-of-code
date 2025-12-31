from collections import defaultdict
from z3 import *
from itertools import combinations


def parse_input(s: str):
    file = open(s, "r")
    content = file.read().splitlines()
    machines = []

    for line in content:
        arr = line.split(" ")
        buttons = []
        for button in arr[1:-1]:
            buttons.append(
                tuple(int(indicator) for indicator in button.strip("()").split(","))
            )
        machines.append(
            [
                arr[0].strip("[]"),
                buttons,
                [int(voltage) for voltage in arr[-1].strip("{}").split(",")],
            ]
        )
    return machines


def press_silver(start, button):
    arr = list(start)
    for i in button:
        if arr[i] == "#":
            arr[i] = "."
        else:
            arr[i] = "#"
    return "".join(arr)


def solve_silver(s: str):
    machines = parse_input(s)
    total_presses = 0

    for goal, buttons, _ in machines:
        presses = 1
        while presses < len(buttons):
            done = False
            for comb in combinations(buttons, presses):
                curr = "." * len(goal)
                for button in comb:
                    curr = press_silver(curr, button)
                if curr == goal:
                    done = True
                    break

            if done:
                total_presses += presses
                break
            presses += 1

    print(f"[SILVER] {total_presses}")


def solve_gold(s: str):
    machines = parse_input(s)
    total_presses = 0

    for _, buttons, goal in machines:
        button_map = defaultdict(set)

        for i in range(len(buttons)):
            button = buttons[i]
            for j in button:
                button_map[j].add(i)

        x = [Int("x%s" % i) for i in range(len(buttons))]
        opt = Optimize()

        for i in range(len(goal)):
            opt.add(sum(x[var] for var in button_map[i]) == goal[i])

        for var in x:
            opt.add(var >= 0)

        opt.minimize(sum(x))
        opt.check()
        m = opt.model()

        total = sum(m[var].as_long() for var in x)
        total_presses += total
    print(f"[GOLD] {total_presses}")


solve_silver("input.txt")
solve_gold("input.txt")
