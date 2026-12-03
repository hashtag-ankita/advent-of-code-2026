from collections import Counter

# Code for Day 2 of the Advent of Code challenge
COLORS = 'roygbv'

def part1(input_data):
    # Note: Here the input data is a program (in the form of a string)
    # that needs to be processed, and then we find the final total distance.

    total_distance = 0
    start = 0

    for color in input_data:
        temp_distance = 0
        if color == COLORS[start]:
            temp_distance += 6
        else:
            while color != COLORS[start]:
                temp_distance += 1
                start = (start + 1) % len(COLORS)
        total_distance += temp_distance

    return total_distance


priority = 'rvbgyo'

def part2(input_data):
    # Note: here the input is to be rearranged to cover the maximum distance, and then we find the total distance.
    total_distance = 0
    start = 0

    # Count the frequency of each color in the input data
    color_freq = Counter(input_data)

    # Create a new string with colors sorted based on the priority order
    sorted_colors = ""
    for color in priority:
        if color in color_freq:
            sorted_colors += color * color_freq[color]

    # Calculate the total distance based on the sorted colors
    for color in sorted_colors:
        if color == COLORS[start]:
            total_distance += 6
        else:
            start = (start + 5) % len(COLORS)
            total_distance += 5

    return total_distance
