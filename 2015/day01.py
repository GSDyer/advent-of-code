# day01.py

def parse_input(file_path):
    with open(file_path) as f:
        return f.read()

def part1(data):
    floor = 0
    for char in data:
        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1
    return floor

def part2(data):
    floor, index = 0, 0
    for char in data:
        if char == '(':
            floor += 1
            index += 1
        elif char == ')':
            floor -= 1
            index += 1
        if floor < 0:
            break

    return index

# ===== Main program =====
def main():
    input_file = "inputs/day01.txt"  # Replace XX with the day number
    data = parse_input(input_file)

    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()