# day03.py
from itertools import combinations

def parse_input(file_path):
    with open(file_path) as f:
        return f.read().splitlines()

def get_trees(data):
    return {
        (row_idx, col_idx)
        for row_idx, row in enumerate(data)
        for col_idx, cell in enumerate(row)
        if cell == "#"
    }

def part1(data):
    number_of_squares = 0
    trees = get_trees(data)

    for i in range(len(data)):
        row_coords = {coord for coord in trees if coord[0] == i}
        for a, b in combinations(row_coords, 2):
            distance = abs(b[1] - a[1])
            bottom_a = (a[0] + distance, a[1])
            bottom_b = (b[0] + distance, b[1])
            if bottom_a in trees and bottom_b in trees:
                number_of_squares += 1

    return number_of_squares

def part2(data):
    number_of_squares = 0
    trees = get_trees(data)

    for tree in trees:
        second_tree_list = {coord for coord in trees if (coord[0] > tree[0]) and (coord[1] >= tree[1]) and coord != tree}
        for second_tree in second_tree_list:
            vector = (
                second_tree[0] - tree[0],
                second_tree[1] - tree[1]
            )
            rotated_vector = (vector[1], -vector[0])
            bottom_left = (tree[0] + rotated_vector[0], tree[1] + rotated_vector[1])
            bottom_right = (second_tree[0] + rotated_vector[0], second_tree[1] + rotated_vector[1])
            if bottom_left in trees and bottom_right in trees:
                number_of_squares += 1

    return number_of_squares

# ===== Main program =====
def main():
    input_file = "2026/inputs/day03.txt"  # Replace XXXX with year and XX with the day number
    data = parse_input(input_file)
    result1 = part1(data)
    result2 = part2(data)

    print(f"Part 1: {result1}")
    print(f"Part 2: {result2}")

if __name__ == "__main__":
    main()