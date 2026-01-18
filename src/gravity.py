def apply_gravity(board):
    g = board.grid
    R, C = board.rows, board.cols

    for c in range(C):
        stack = []
        for r in range(R):
            if g[r][c] != 0:
                stack.append(g[r][c])

        # umple de jos în sus
        r = R - 1
        for val in reversed(stack):
            g[r][c] = val
            r -= 1

        # restul devine 0
        for i in range(r, -1, -1):
            g[i][c] = 0
