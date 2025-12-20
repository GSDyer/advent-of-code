# day02.py

def parse_input(file_path):
    with open(file_path) as f:
        return f.read().splitlines()

def part1(data):
    paper = 0
    for present in data:
        a, b, c = map(int, present.split("x"))
        paper += ((2 * a * b) + (2 * a * c) + (2 * b * c))
        paper += min((a * b), (a * c), (b * c))
    return paper

def part2(data):
    ribbon = 0
    for present in data:
        a, b, c = map(int, present.split("x"))
        ribbon += 2 * min((a + b), (a + c), (b + c))
        ribbon += (a * b * c)
    return ribbon

# ===== Main program =====
def main():
    input_file = "2015/inputs/day02.txt"  # Replace XXXX with year and XX with the day number
    data = parse_input(input_file)
    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()