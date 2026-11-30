"""
Conway's Game of Life - console version.

How to run:
    python3 game_of_life.py
    python3 game_of_life.py --width 30 --height 15 --generations 50 --delay 0.2
    python3 game_of_life.py --seed 42        # same random start every time

Time spent: 30 minutes in coding and 15 minutes in testing and practicing.
AI tools used: Claude. I used it to generate an initial version and to explain
parts I was unsure about. I then reworked the code myself: switched the board to a
NumPy array, replaced the nested offset loops with an explicit NEIGHBOUR_OFFSETS
list, and rewrote next_generation with plain loops for readability.
"""

import argparse
import time
import numpy as np

ALIVE = "#"
DEAD = "."

NEIGHBOUR_OFFSETS = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0,  1), ( 0, -1),
    ( 1,  1), ( 1, 0), ( 1, -1)
]


def create_random_board(width, height, alive_probability=0.3):
    return np.random.rand(height, width) < alive_probability

def count_live_neighbours(board, row, col):
    height, width = board.shape
    count = 0
    for d_row, d_col in NEIGHBOUR_OFFSETS:
        r = row + d_row
        c = col + d_col
        if 0 <= r < height and 0 <= c < width and board[r][c]:
            count += 1
    return count


def next_cell_state(is_alive, live_neighbours):
    if is_alive:
        return live_neighbours in (2, 3)
    return live_neighbours == 3


def next_generation(board):
    height, width = board.shape
    new_board = []
    for row in range(height):
        new_row = []
        for col in range(width):
            neighbours = count_live_neighbours(board, row, col)
            alive_next = next_cell_state(board[row][col], neighbours)
            new_row.append(alive_next)
        new_board.append(new_row)
    return np.array(new_board) 


def print_board(board, generation):
    print(f"Generation {generation}")
    for row in board:
        print("".join(ALIVE if cell else DEAD for cell in row))
    print()


def run(width, height, generations, delay):
    board = create_random_board(width, height)
    for generation in range(generations):
        print_board(board, generation)
        board = next_generation(board)
        time.sleep(delay)


def parse_args():
    parser = argparse.ArgumentParser(description="Conway's Game of Life")
    parser.add_argument("--width", type=int, default=20, help="board width")
    parser.add_argument("--height", type=int, default=10, help="board height")
    parser.add_argument("--generations", type=int, default=20, help="number of generations")
    parser.add_argument("--delay", type=float, default=0.5, help="pause between generations (s)")
    parser.add_argument("--seed", type=int, default=None, help="random seed (optional)")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    if args.seed is not None:
        np.random.seed(args.seed)
    run(args.width, args.height, args.generations, args.delay)