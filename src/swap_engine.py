from detector import detect_all_formations

DIRS = [(0,1),(0,-1),(1,0),(-1,0)]  # dreapta, stânga, jos, sus

def try_swap_and_check(board, r1, c1, r2, c2):
    """Face swap, verifică dacă apare formațiune, apoi reface."""
    g = board.grid

    # swap temporar
    g[r1][c1], g[r2][c2] = g[r2][c2], g[r1][c1]

    formations = detect_all_formations(board)

    # anulează swap
    g[r1][c1], g[r2][c2] = g[r2][c2], g[r1][c1]

    return len(formations) > 0

def find_any_valid_swap(board):
    R, C = board.rows, board.cols

    for r in range(R):
        for c in range(C):
            for dr, dc in DIRS:
                rr, cc = r + dr, c + dc
                if 0 <= rr < R and 0 <= cc < C:
                    if board.grid[r][c] != board.grid[rr][cc]:
                        if try_swap_and_check(board, r, c, rr, cc):
                            return (r, c, rr, cc)

    return None
