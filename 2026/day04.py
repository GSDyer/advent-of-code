# day04.py

def parse_input(file_path):
    with open(file_path) as f:
        return f.read().splitlines()

def minimum_instructions(barcode):
    length = len(barcode)

    for i in range(1, length + 1):
        flag = True
        solution = [None] * i
        for j, colour in enumerate(barcode):
            if colour == "?":
                continue

            index = j % i
            if solution[index] is None:
                solution[index] = colour
            elif solution[index] != colour:
                flag = False
                break
        if flag == True:
            return i

def part1(data):
    solution = 0
    for i in range(len(data)):
        solution += minimum_instructions(data[i])
    
    return solution

def part2(data):
    giant_barcode = "".join(data)
    return minimum_instructions(giant_barcode)

# ===== Main program =====
def main():
    input_file = "2026/inputs/day04.txt"  # Replace XXXX with year and XX with the day number
    data = parse_input(input_file)

    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()