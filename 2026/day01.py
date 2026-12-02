# day01.py
from collections import Counter

def parse_input(file_path):
    with open(file_path) as f:
        return f.read().splitlines()

def part1(data):
    counts = Counter(data)
    top3 = counts.most_common(3)
    return int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])

def part2(data):
    counts = Counter(data)
    bottom3 = sorted(counts.items(), key=lambda x: x[1])[:3] #bottom3 is tuple, we want to sort by 2nd element of tuple (the count)
    return int(bottom3[0][0]) * int(bottom3[1][0]) * int(bottom3[2][0])

# ===== Main program =====
def main():
    input_file = "2026/inputs/day01.txt"  # Replace XXXX with year and XX with the day number
    data = parse_input(input_file)

    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()