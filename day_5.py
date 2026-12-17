# Code for day 5 of the Advent of Code challenge
from itertools import product

# * For reference, from the question:
# * -----------------------------------------
# * [A] -> appends A to the displayed value (if 0, it becomes A)
# * [*A] -> multiplies the displayed value by A
# * [/A] -> divides the displayed value by A (rounded down)
# * [A->B] -> replaces all instances of A in the displayed value with B
# * [oct] -> replaces the displayed value with the digits of its octal representation
# * [bksp] -> removes rightmost digit of the displayed value
# * -----------------------------------------

def part1(input_data):
    # Here we need to make combinations of 3 buttons each and
    # find all the possible values it can reach from a starting value of 0
    nums = set() 

    # 0 is starting displayed value
    nums.add(0)

    # All possible combination of buttons, atmost 3
    for i in range(1,4):
        button_combinations = list(product(input_data, repeat=i))

        for button_combination in button_combinations:
            displayed_value = buttons("0", button_combination)

            if displayed_value not in nums:
                # print(displayed_value)
                nums.add(displayed_value)

    return sum(nums)

def convert_octal(num):
    # converts number into its octal representation

    oct = ""
    while num:
        rem = str(num % 8)
        num //= 8

        oct = rem + oct
    return oct


def buttons(displayed_value, button_list):
    prev = displayed_value
    
    for button in button_list:
        if "*" in button: # [*A]
            if displayed_value == "0":
                continue
            displayed_value = str(int(displayed_value) * int(button[2:-1]))
    
        elif "/" in button: # [/A]
            if displayed_value == "0":
                continue
            displayed_value = str(int(displayed_value) // int(button[2:-1]))
    
        elif "->" in button: # [A->B]
            num_list = button.split("->") # should break as ["[A", "B]"]
            if num_list[0][1:] not in displayed_value:
                continue
            displayed_value = str(int(displayed_value.replace(num_list[0][1:], num_list[1][:-1])))
    
        elif "oct" in button: # [oct]
            if displayed_value == "0" or int(displayed_value) <= 8:
                continue
            displayed_value = convert_octal(int(displayed_value))
    
        elif "bksp" in button: # [bksp]
            if len(displayed_value) >= 2: # if 2 digits or more
                displayed_value = displayed_value[:-1]
            else: # if single digit
                displayed_value = "0"
    
        else: # [A]
            if displayed_value == "0":
                displayed_value = button[1:-1]
            else:
                displayed_value += button[1:-1]

        if len(displayed_value) > 4:
            displayed_value = prev

    return int(displayed_value)


def part2(input_data):
    # * Taken help from https://github.com/edrumm/advent-of-code-2026/blob/master/day5/day5_pt2.py#L39
    nums = set() # set of int
    store = set([0]) # set of int

    while store:
        d_stored = store.pop()
        nums.add(d_stored)

        for instr_num in range(len(input_data)):
            new_disp = buttons(str(d_stored), input_data[instr_num: instr_num + 1])

            if new_disp not in nums and new_disp not in store:
                store.add(int(new_disp))

    return sum(nums)
