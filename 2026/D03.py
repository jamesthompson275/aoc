import Examples.D03 as ex
from get_data import get_input_data

grid = get_input_data(3)
# grid = ex.P1_B

p1_squares = 0
for r, row in enumerate(grid[:-1]):
    for c, cell in enumerate(row[:-1]):
        if cell == "#":
            # Look right of tree
            for i, right_cell in enumerate(row[c + 1 :], start=1):
                if (
                    right_cell == "#" and r + i < len(grid) and grid[r + i][c] == grid[r + i][c + i] == "#"
                ):  # Top Right  # Prevent looking outside grid  # Check bottom of square
                    p1_squares += 1


print(f"P1: {p1_squares} squares in grid")

# grid = ex.P2_E

p2_squares = 0
for r, row in enumerate(grid[:-1]):
    for c, cell in enumerate(row[:-1]):
        if cell == "#":  # Pivot point
            for size in range(1, min(len(grid), len(row))):
                for step in range(size):
                    tr_r = r + step
                    tr_c = c + size - step
                    bl_r = r + size - step
                    bl_c = c - step
                    br_r = bl_r + step
                    br_c = tr_c - step
                    if (
                        # Top right
                        tr_r < len(grid)
                        and tr_c < len(row)
                        and tr_c > c
                        and grid[tr_r][tr_c] == "#"
                        # Bottom left
                        and bl_r < len(grid)
                        and bl_c >= 0
                        and grid[bl_r][bl_c] == "#"
                        # Bottom right
                        and br_r < len(grid)
                        and br_c >= 0
                        and grid[br_r][br_c] == "#"
                    ):
                        p2_squares += 1

                        # print(f"Size:{size} Step:{step}")
                        # print(
                        #     "\n".join(
                        #         [
                        #             "".join(
                        #                 [
                        #                     (
                        #                         "#"
                        #                         if (i, j) in [(r, c), (tr_r, tr_c), (bl_r, bl_c), (br_r, br_c)]
                        #                         else "."
                        #                     )
                        #                     for j in range(len(row))
                        #                 ]
                        #             )
                        #             for i in range(len(grid))
                        #         ]
                        #     )
                        # )
print(f"P2: {p2_squares} squares found")


# Claude suggestion
from itertools import permutations


def count_squares(grid):
    # Just get the coordinates of the trees then check if desired corners are in the set.  No need to worry about index out of bounds
    trees = {(r, c) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == "#"}
    p1 = p2 = 0
    # Create a list of every possible line between each point
    print(len(list(permutations(trees, 2))))
    for (r1, c1), (r2, c2) in permutations(trees, 2):
        dr, dc = r2 - r1, c2 - c1
        # Only consider lines that are down (or horizontal) and right
        if dr >= 0 and dc > 0 and (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
            p2 += 1
            p1 += dr == 0
    return p1, p2


print(count_squares(grid))
