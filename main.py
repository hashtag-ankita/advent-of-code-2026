import utils
import day_1, day_2

def main():
    choice = input("Enter the day number for their solution: ")

    if choice == "1":
        day1()
    elif choice == "2":
        day2()
    else:
        print("Invalid choice. Please enter a valid day number (1 or 2).")


# * For day 1 -----------------------------------
def day1():
    # extracting input data for day 1
    with open('inputs/day-1.txt', 'r') as file:
        input_data_1 = [line.strip() for line in file.readlines()]

    result_1_1 = day_1.part1(input_data_1)
    print(f"Result for Day 1, Part 1: {result_1_1}")

    result_1_2 = day_1.part2(input_data_1)
    print(f"Result for Day 1, Part 2: {result_1_2}")


# * For day 2 -----------------------------------
def day2():
    # extracting input data for day 2
    with open('inputs/day-2.txt', 'r') as file:
        input_data_2 = "".join([line.strip() for line in file.readlines()])

    result_2_1 = day_2.part1(input_data_2)
    print(f"Result for Day 2, Part 1: {result_2_1}")

    result_2_2 = day_2.part2(input_data_2)
    print(f"Result for Day 2, Part 2: {result_2_2}")

if __name__ == "__main__":
    main()