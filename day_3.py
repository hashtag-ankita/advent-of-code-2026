# Code for day 3 of the Advent of Code challenge

def part1(input_data):
    # Note: Here the first tree of the potential square is considered first and the rest is checked at equal gaps
    squares = 0
    rows, columns = len(input_data), len(input_data[0])

    for row in range(rows):
        for col in range(columns):
            if input_data[row][col] == "#":
                squares += check_square(input_data, row, col, rows)

    return squares

# A helper function to check if a square can be formed starting from a given position
def check_square(lst, r, c, k):
    temp = 0
    for gap in range(1, k):
        if (r+gap >= k or c+gap >= k):
            break

        temp += ((lst[r+gap][c] == "#") and (lst[r][c+gap] == "#") and (lst[r+gap][c+gap] == "#"))

    return temp


def part2(input_data):
    # Note: Here we need to find the squares like previous part but also we have to find any rotated squares as well
    squares = 0
    rows, columns = len(input_data), len(input_data[0])

    # * Initially considered counting normal squares separately using part1(),
    # * but the vector approach below can find both normal and rotated squares.
    # squares += part1(input_data)

    trees = []
    trees_set = set()
    square_sets = set()

    # Collect the coordinates of all trees (#) in the grid
    # Using a list for indexing and a set for faster membership checks
    for r in range(rows):
        for c in range(columns):
            if input_data[r][c] == "#":
                trees.append((r, c))
                trees_set.add((r, c))

    # Try every unique pair of trees as potential adjacent corners of a square.
    n = len(trees)
    for i in range(n):
        for j in range(i+1,n):
            tree1 = trees[i]
            tree2 = trees[j]

            # Calculate the vector from tree1 to tree2
            diffx = tree2[0] - tree1[0]
            diffy = tree2[1] - tree1[1]

            # * Rotating this vector by 90 degrees given two possible
            # * perpendicular vectors: (diffy, -diffx) and (-diffy, diffx).

            # * CASE 1: Rotate the vector 90 degrees in one direction.
            tree3_1 = (tree1[0] + diffy, tree1[1] - diffx)
            tree4_1 = (tree2[0] + diffy, tree2[1] - diffx)

            # Check whether both remaining corners contain trees.
            if tree3_1 in trees_set and tree4_1 in trees_set:
                # Sort the coordinates to avoid counting the same square twice.
                temp = tuple(sorted((tree1, tree2, tree3_1, tree4_1)))
                square_sets.add(temp)

            # * CASE 2: Rotate the vector 90 degrees in the opposite direction.
            tree3_2 = (tree1[0] - diffy, tree1[1] + diffx)
            tree4_2 = (tree2[0] - diffy, tree2[1] + diffx)

            # Check whether both remaining corners contain trees.
            if tree3_2 in trees_set and tree4_2 in trees_set:
                # Sort the coordinates to avoid counting the same square twice.
                temp = tuple(sorted((tree1, tree2, tree3_2, tree4_2)))
                square_sets.add(temp)

    # Count all unique squares found.
    squares += len(square_sets)

    return squares
