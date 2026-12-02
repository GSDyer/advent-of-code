# day01.py

def parse_input(file_path):
    with open(file_path) as f:
        return f.read().splitlines()

def part1(data):
    id_count = {}
    for i in data:
        if i in id_count:
            id_count[i] += 1
        else:
            id_count[i] = 1
    top3 = sorted(id_count.items(), key=lambda x: x[1], reverse=True)[:3]
    top3 = [int(key) for key, count in top3]
    return top3[0] * top3[1] * top3[2]

def part2(data):
    id_count = {}
    for i in data:
        if i in id_count:
            id_count[i] += 1
        else:
            id_count[i] = 1
    top3 = sorted(id_count.items(), key=lambda x: x[1], reverse=False)[:3]
    top3 = [int(key) for key, count in top3]
    return top3[0] * top3[1] * top3[2]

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