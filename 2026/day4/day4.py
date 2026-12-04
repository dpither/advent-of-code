def parse_input(s: str):
    file = open(s, "r")
    content = file.read().splitlines()
    return content


def solve_silver(s: str):
    barcodes = parse_input(s)

    tot = 0

    def can_print(barcode: str, l: int) -> bool:
        buckets = list("?" * l)
        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue
            bucket = i % l
            if buckets[bucket] != "?" and buckets[bucket] != barcode[i]:
                return False
            buckets[bucket] = barcode[i]
        return True

    for barcode in barcodes:
        for l in range(1, len(barcode) + 1):
            if can_print(barcode, l):
                tot += l
                break

    return tot


def solve_gold(s: str):
    barcodes = parse_input(s)
    barcode = "".join(barcodes)

    def can_print(barcode: str, l: int) -> bool:
        buckets = list("?" * l)
        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue
            bucket = i % l
            if buckets[bucket] != "?" and buckets[bucket] != barcode[i]:
                return False
            buckets[bucket] = barcode[i]
        return True

    for l in range(1, len(barcode) + 1):
        if can_print(barcode, l):
            return l


print(f"[SILVER] {solve_silver("input.txt")}")
print(f"[GOLD] {solve_gold("input.txt")}")
