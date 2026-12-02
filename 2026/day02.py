# dayXX.py
from collections import Counter

def parse_input(file_path):
    with open(file_path) as f:
        return f.read().strip()

colours = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def part1(data):
    current_position = 0
    distance_travelled = 0
    for i in data:
        new_position = colours[i]

        distance = (new_position - current_position) % 6

        if distance == 0:
            distance = 6

        distance_travelled += distance
        current_position = new_position
        
    return distance_travelled

def part2(data):
    colour_counter = Counter(data)
    order = ["r", "v", "b", "g", "y", "o"] #reverse order with r first is order of distance from longest to shortest

    distance_travelled = 0
    current_position = 0

    for colour in order:
        if colour in colour_counter:
            new_position = colours[colour]

            distance = (new_position - current_position) % 6
            if distance == 0:
                distance = 6

            #first distance is in case we are travelling from one colour to another
            #second is all the remaining times we loop to same colour (with distance 6)
            distance_travelled += distance
            distance_travelled += (colour_counter[colour] - 1) * 6

            current_position = new_position

    return distance_travelled

# ===== Main program =====
def main():
    input_file = "2026/inputs/day02.txt"  # Replace XXXX with year and XX with the day number
    data = parse_input(input_file)

    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()