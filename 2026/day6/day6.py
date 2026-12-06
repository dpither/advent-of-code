from collections import defaultdict, deque


def parse_input(s: str):
    file = open(s, "r")
    content = file.read().splitlines()
    graph = defaultdict(set)
    for line in content:
        i, rest = line.split("-")
        connections = rest.split(",")
        for nbr in connections:
            graph[i].add(nbr)
            graph[nbr].add(i)
    return graph


def solve_silver(s: str):
    graph = parse_input(s)
    test = 0

    def max_depth(start: str) -> int:
        depth = 0
        q = deque([start])
        visited = set([start])
        while q:
            n = len(q)
            for _ in range(n):
                val = q.popleft()
                for nbr in graph[val]:
                    if nbr not in visited:
                        visited.add(nbr)
                        q.append(nbr)
            depth += 1
        return depth

    best = float("inf")
    middle = -1
    for key in graph:
        depth = max_depth(key)
        if depth < best:
            middle = key
            best = depth
    return middle


def solve_gold(s: str):
    graph = parse_input(s)

    def build_dist(start: str):
        depth = 0
        q = deque([start])
        dist = defaultdict(int)
        visited = set([start])
        while q:
            n = len(q)
            for _ in range(n):
                val = q.popleft()
                dist[val] = depth
                for nbr in graph[val]:
                    if nbr not in visited:
                        visited.add(nbr)
                        q.append(nbr)
            depth += 1
        return dist

    dist_2 = build_dist("2")
    dist_3 = build_dist("3")

    coords = defaultdict(list)
    assigned = set()
    assigned.update([(47, 30), (29, 59), (56, 35)])
    coords["1"] = [47, 30]
    coords["2"] = [29, 59]
    coords["3"] = [56, 35]

    # Coordinate that worked for my input to solve the first neighbours (a point that lies in between the other two)
    q = deque()
    for nbr in graph["1"]:
        coords[nbr] = coords["1"][:]
        if dist_2[nbr] > dist_2["1"] and dist_3[nbr] > dist_3["1"]:
            coords[nbr][1] -= 1
            q.append((nbr, 0, -1))
        elif dist_2[nbr] < dist_2["1"] and dist_3[nbr] < dist_3["1"]:
            coords[nbr][1] += 1
            q.append((nbr, 0, 1))
        elif dist_2[nbr] > dist_2["1"] and dist_3[nbr] < dist_3["1"]:
            coords[nbr][0] += 1
            q.append((nbr, 1, 0))
        else:
            coords[nbr][0] -= 1
            q.append((nbr, -1, 0))
        assigned.add((coords[nbr][0], coords[nbr][1]))

    def assign_coord(val: str, dx: int, dy: int):
        known = []
        for nbr in graph[val]:
            if nbr in coords:
                known.append(coords[nbr][:])
        if len(known) == 2:
            x1, y1 = known[0]
            x2, y2 = known[1]
            if (x1, y2) in assigned:
                coords[val] = [x2, y1]
            else:
                coords[val] = [x1, y2]
        else:
            coords[val] = known[0]
            coords[val][0] += dx
            coords[val][1] += dy
        assigned.add((coords[val][0], coords[val][1]))

    while q:
        val, dx, dy = q.popleft()
        for nbr in graph[val]:
            if nbr in coords:
                continue
            else:
                assign_coord(nbr, dx, dy)
                q.append((nbr, dx, dy))

    return coords["2026"]


print(f"[SILVER] {solve_silver("input.txt")}")
print(f"[GOLD] {solve_gold("input.txt")}")
