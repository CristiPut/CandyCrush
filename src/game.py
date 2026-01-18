from detector import detect_all_formations
from gravity import apply_gravity
from refill import refill_board
from swap_engine import find_any_valid_swap

def play_one_game(board, target):
    score = 0
    cascades = 0
    swaps = 0
    moves_to_10000 = None

    while True:
        # ---- 1) rezolvăm toate cascadele ----
        while True:
            formations = detect_all_formations(board)
            if not formations:
                break

            for sc, cells in formations:
                for (r,c) in cells:
                    board.grid[r][c] = 0
                score += sc

            apply_gravity(board)
            refill_board(board)
            cascades += 1

            if score >= target and moves_to_10000 is None:
                moves_to_10000 = swaps

        # ---- 2) căutăm un swap valid ----
        move = find_any_valid_swap(board)

        if move is None:
            return score, swaps, cascades, False, "NO_MOVES", moves_to_10000

        # aplicăm swap-ul găsit
        r1, c1, r2, c2 = move
        board.grid[r1][c1], board.grid[r2][c2] = board.grid[r2][c2], board.grid[r1][c1]
        swaps += 1

        if score >= target:
            return score, swaps, cascades, True, "REACHED_TARGET", moves_to_10000
