# dayXX.py

def parse_input(file_path):
    with open(file_path) as f:
        return f.read().splitlines()

def part1(data):
    # TODO: implement solution
    return None

def part2(data):
    # TODO: implement solution
    return None

# ===== Main program =====
def main():
    input_file = "XXXX/inputs/dayXX.txt"  # Replace XXXX with year and XX with the day number
    data = parse_input(input_file)

    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()