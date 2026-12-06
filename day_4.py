# Code for Day 4 of the Advent of Code Challenge

def part1(input_data):
    # Here we need to find the total number of required instruction (shortest length preferrably)
    req_instructions = 0

    for barcode in input_data:
        # * Case 1: There is no '?' in the barcodes
        if '?' not in barcode:
            req_instructions += find_shortest_repeating_substring(barcode)
        else: # * case 2: If there missing barcode letters, i.e. "?"
            unique_letters = set()
            for s in barcode:
                if s == "?":
                    continue
                unique_letters.add(s)

            n = len(unique_letters)

            # * Case 2.1: requires length 1 instruction
            # if there's only 1 unique letter throughout, it should require only 1 length instructions
            if n <= 1:
                req_instructions += 1
            else: # * Case 2.2: requires length >1 instruction
                # if number of unique letters is more than 1, then that is the minimum number of letters required for the instruction for sure
                for instr_len in range(n, len(barcode)+1):
                    barcode_pieces = []
                    for k in range(0, len(barcode), instr_len):
                        barcode_pieces.append(barcode[k:k+instr_len])

                    shortest_str = ""                    
                    for _ in range(instr_len):
                        shortest_str += "?"

                    not_possible = False

                    for barcode_piece in barcode_pieces:
                        if not_possible:
                            # if this is true, it means this length of instruction isn't a possibility
                            # so we break the loop and move to next length check
                            break

                        i, j = 0, 0
                        # i -> iterating barcode_piece
                        # j -> interacting shortest_str

                        while i < len(barcode_piece) and j < instr_len:
                            if barcode_piece[i] != "?" and shortest_str[j] != "?":
                                if barcode_piece[i] != shortest_str[j]:
                                    not_possible = True
                                    break
                            elif shortest_str[j] == "?" and barcode_piece[i] != "?":
                                shortest_str = shortest_str[:j] + barcode_piece[i] + shortest_str[j+1:]
                            i += 1
                            j += 1

                    if not not_possible:
                        req_instructions += instr_len 
                        break

    return req_instructions


def find_shortest_repeating_substring(input_string):
    shortest_substring = ""
    i, j = 0, 0

    for i in range(len(input_string)):
        if not shortest_substring or shortest_substring[j] != input_string[i]:
            shortest_substring = input_string[:i+1]
        else:
            j = (j + 1) % len(shortest_substring)

    return len(shortest_substring)


def part2(input_data):
    input_text = ""
    for input in input_data:
        input_text += input

    input_list = []
    input_list.append(input_text)

    return part1(input_list)
