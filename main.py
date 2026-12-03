from utils import read_input
from day_1 import part1, part2

def main():
    #* For day 1, part 1 -----------------------------------
    input_data_1_1 = read_input('inputs/day-1.txt')

    result_1_1 = part1(input_data_1_1)
    print(f"Result for Day 1, Part 1: {result_1_1}\n -----------------------------------------------------------")

    #* For day 1, part 2 -----------------------------------
    input_data_1_2 = read_input('inputs/day-1.txt')

    result_1_2 = part2(input_data_1_2)
    print(f"Result for Day 1, Part 2: {result_1_2}\n -----------------------------------------------------------")


if __name__ == "__main__":
    main()