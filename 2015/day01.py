# dayXX.py

def parse_input(file_path):
    """Read input file and return a list of lines."""
    with open(file_path) as f:
        return f.read().splitlines()

def part1(data):
    """Solve part 1 of the puzzle."""
    # TODO: implement solution
    return None

def part2(data):
    """Solve part 2 of the puzzle."""
    # TODO: implement solution
    return None

# ===== Main program =====
def main():
    input_file = "inputs/dayXX.txt"  # Replace XX with the day number
    data = parse_input(input_file)

    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()