import random

def refill_board(board):
    g = board.grid
    R, C = board.rows, board.cols

    for c in range(C):
        for r in range(R):
            if g[r][c] == 0:
                g[r][c] = random.randint(1, 4)
