from collections import Counter

import Examples.D09 as ex
from get_data import get_input_data


def board_to_string(board):
    return "\n".join(["".join(row) for row in board])


def print_board(board):
    print(board_to_string(board))


def price_board(board):
    trace_cost = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        ".": 0,
        "#": 0,
    }
    if all(t == "#" for t in board[0]):
        board = remove_border(board)
    print_time = 0
    for r, row in enumerate(board, 0):
        for c, trace in enumerate(row, 0):
            print_time += trace_cost[trace] * (1 + r + c * 1000)
    return print_time


def add_border(board):
    # Add a border of obstacles to remove fear of -1 and len indexing
    new_board = [["#"] * (len(board[0]) + 2)]
    for i, row in enumerate(board):
        new_board.append(["#"] + row + ["#"])
    new_board.append(["#"] * (len(board[0]) + 2))
    return new_board


def remove_border(board):
    return [row[1:-1] for row in board[1:-1]]


POSSIBLE_TRACES = {"|", "-", "F", "7", "L", "J"}
UP_TRACES = {"|", "F", "7"}
DOWN_TRACES = {"|", "L", "J"}
LEFT_TRACES = {"-", "F", "L"}
RIGHT_TRACES = {"-", "7", "J"}


def get_possible_trace(r, c, board) -> set[str]:
    possible_trace: set[str] = POSSIBLE_TRACES.copy()
    # Find traces that should connect.  We do not return because part 2 might try wrong traces
    if board[r - 1][c] in UP_TRACES and board[r + 1][c] in DOWN_TRACES:
        possible_trace = {"|"}
    if board[r][c - 1] in LEFT_TRACES and board[r][c + 1] in RIGHT_TRACES:
        possible_trace = {"-"}
    if board[r - 1][c] in UP_TRACES and board[r][c - 1] in LEFT_TRACES:
        possible_trace = {"J"}
    if board[r - 1][c] in UP_TRACES and board[r][c + 1] in RIGHT_TRACES:
        possible_trace = {"L"}
    if board[r + 1][c] in DOWN_TRACES and board[r][c - 1] in LEFT_TRACES:
        possible_trace = {"7"}
    if board[r + 1][c] in DOWN_TRACES and board[r][c + 1] in RIGHT_TRACES:
        possible_trace = {"F"}

    # Remove traces that cannot connect to
    if board[r - 1][c] in {"-", "J", "L", "#"}:  # One above does not go down
        possible_trace -= DOWN_TRACES
    if board[r + 1][c] in {"-", "F", "7", "#"}:  # One below does not go up
        possible_trace -= UP_TRACES
    if board[r][c - 1] in {"|", "7", "J", "#"}:  # One left does not go right
        possible_trace -= RIGHT_TRACES
    if board[r][c + 1] in {"|", "F", "L", "#"}:  # One right does not go left
        possible_trace -= LEFT_TRACES
    return possible_trace


def solve_definite_traces(damaged, board):
    previous_damaged = -1
    while previous_damaged != (previous_damaged := len(damaged)):
        for r, c in damaged.copy():
            possible_trace = get_possible_trace(r, c, board)

            if len(possible_trace) == 1:
                board[r][c] = next(iter(possible_trace))
                damaged.remove((r, c))


raw_data = get_input_data(9)
raw_data = ex.P1_A

board = [list(row) for row in raw_data]
board = add_border(board)

# Collection of damaged traces
damaged: set[tuple[int, int]] = set(
    [(r, c) for r, row in enumerate(board) for c, trace in enumerate(row) if trace == "."]
)

solve_definite_traces(damaged, board)

print_board(board)
print("Part 1:", price_board(board))

damaged_counts = {(r, c): len(get_possible_trace(r, c, board)) for r, c in damaged}
damaged_trace = min(damaged_counts, key=lambda k: damaged_counts[k])
# with open("output.txt", "w") as f:
#     print(board_to_string(board), file=f)

# print("DONE")
