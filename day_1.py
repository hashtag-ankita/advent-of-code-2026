from collections import Counter
# Code for Day 1 of the Advent of Code challenge

def part1(input_data):
    # Note: Here the input data should be a list of IDs which needs to be processed,
    # and then we find the top 3 most frequent IDs and return their product.

    # Count the frequency of each ID
    id_counts = Counter(input_data)

    # Find the top 3 most common IDs
    top_3_ids = id_counts.most_common(3)

    # Calculate the product of the top 3 IDs
    product = 1
    for id, count in top_3_ids:
        product *= int(id)  # Assuming IDs are numeric strings

    return product


def part2(input_data):
    # Note: Same input data is to be used but this time we find 3 least common IDs and return their product.

    # Count the frequency of each ID
    id_counts = Counter(input_data)

    # Find the 3 least common IDs
    least_3_ids = id_counts.most_common()[:-4:-1]

    # Calculate the product of the least 3 IDs
    product = 1
    for id, count in least_3_ids:
        product *= int(id)  # Assuming IDs are numeric strings

    return product