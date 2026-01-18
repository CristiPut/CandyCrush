def detect_all_formations(board):
    R, C = board.rows, board.cols
    g = board.grid

    formations = []   # (scor, set_celule)

    # ======== LINII DE 3 ========
    for r in range(R):
        for c in range(C - 2):
            if g[r][c] != 0 and g[r][c] == g[r][c+1] == g[r][c+2]:
                cells = {(r,c), (r,c+1), (r,c+2)}
                formations.append((5, cells))

    for c in range(C):
        for r in range(R - 2):
            if g[r][c] != 0 and g[r][c] == g[r+1][c] == g[r+2][c]:
                cells = {(r,c), (r+1,c), (r+2,c)}
                formations.append((5, cells))

    # ======== LINII DE 4 ========
    for r in range(R):
        for c in range(C - 3):
            if g[r][c] != 0 and g[r][c] == g[r][c+1] == g[r][c+2] == g[r][c+3]:
                cells = {(r,c),(r,c+1),(r,c+2),(r,c+3)}
                formations.append((10, cells))

    for c in range(C):
        for r in range(R - 3):
            if g[r][c] != 0 and g[r][c] == g[r+1][c] == g[r+2][c] == g[r+3][c]:
                cells = {(r,c),(r+1,c),(r+2,c),(r+3,c)}
                formations.append((10, cells))

    # ======== LINII DE 5 ========
    for r in range(R):
        for c in range(C - 4):
            if (g[r][c] != 0 and
                g[r][c] == g[r][c+1] == g[r][c+2] == g[r][c+3] == g[r][c+4]):
                cells = {(r,c),(r,c+1),(r,c+2),(r,c+3),(r,c+4)}
                formations.append((50, cells))

    for c in range(C):
        for r in range(R - 4):
            if (g[r][c] != 0 and
                g[r][c] == g[r+1][c] == g[r+2][c] == g[r+3][c] == g[r+4][c]):
                cells = {(r,c),(r+1,c),(r+2,c),(r+3,c),(r+4,c)}
                formations.append((50, cells))

    # ======== L (3+3) ========
    patterns_L = [
        [(0,0),(0,1),(0,2),(1,0),(2,0)],   # L orientat în jos-dreapta
        [(0,0),(1,0),(2,0),(2,1),(2,2)],   # rotit 90°
        [(0,2),(1,2),(2,2),(0,1),(0,0)],   # rotit 180°
        [(0,0),(0,1),(0,2),(1,2),(2,2)]    # rotit 270°
    ]

    for r in range(R):
        for c in range(C):
            for pat in patterns_L:
                cells = set()
                ok = True
                color = None
                for dr, dc in pat:
                    rr, cc = r + dr, c + dc
                    if not board.in_bounds(rr, cc):
                        ok = False
                        break
                    if color is None:
                        color = g[rr][cc]
                    if g[rr][cc] != color or g[rr][cc] == 0:
                        ok = False
                        break
                    cells.add((rr, cc))

                if ok:
                    formations.append((20, cells))

    # ======== T (3+3) ========
    patterns_T = [
        [(0,1),(1,0),(1,1),(1,2),(2,1)],   # T în jos
        [(1,0),(0,1),(1,1),(2,1),(1,2)],   # T dreapta
        [(0,1),(1,1),(2,1),(1,0),(1,2)],   # T în sus
        [(1,0),(1,1),(1,2),(0,1),(2,1)]    # T stânga
    ]

    for r in range(R):
        for c in range(C):
            for pat in patterns_T:
                cells = set()
                ok = True
                color = None
                for dr, dc in pat:
                    rr, cc = r + dr, c + dc
                    if not board.in_bounds(rr, cc):
                        ok = False
                        break
                    if color is None:
                        color = g[rr][cc]
                    if g[rr][cc] != color or g[rr][cc] == 0:
                        ok = False
                        break
                    cells.add((rr, cc))

                if ok:
                    formations.append((30, cells))

    # ======== REGULA ANTI-DUBLARE ========
    formations.sort(reverse=True, key=lambda x: x[0])  # prioritate scor mare

    selected = []
    used_cells = set()

    for score, cells in formations:
        if cells.isdisjoint(used_cells):
            selected.append((score, cells))
            used_cells.update(cells)

    return selected
