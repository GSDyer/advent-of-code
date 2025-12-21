# day03.py

def parse_input(file_path):
    with open(file_path) as f:
        return f.read()

dirs = {
    ">": (1, 0),
    "<": (-1, 0),
    "^": (0, -1),
    "v": (0, 1),
}

def part1(data):
    x, y = 0, 0
    visits = set()
    visits.add((x, y))
    for movement in data:
        dx, dy = dirs[movement]
        x += dx
        y += dy
        visits.add((x, y))
    return len(visits)

def part2(data):
    x, y, i, j = 0, 0, 0, 0
    visits = set()
    visits.add((x, y))
    for mover, movement in enumerate(data):
        dx, dy = dirs[movement]
        if mover % 2 == 0:
            x += dx
            y += dy
            visits.add((x, y))
        else:
            i += dx
            j += dy
            visits.add((i, j))
    return len(visits)

# ===== Main program =====
def main():
    input_file = "2015/inputs/day03.txt"  # Replace XXXX with year and XX with the day number
    data = parse_input(input_file)

    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()