def generate_spiral(n: int) -> list[list[int]]:
    if n <= 0:
        return []
    mat = [[0] * n for _ in range(n)]
    r = c = dr = 0
    dc = 1
    for num in range(1, n * n + 1):
        mat[r][c] = num
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n and mat[nr][nc] == 0):
            dr, dc = dc, -dr
        r += dr
        c += dc
    return mat

# Write a function that generates an `n x n` 2D matrix filled with numbers from 1 to `n^2` in clockwise spiral order.

# The spiral starts at the top-left cell (0, 0) moving right, then down, then left, then up, continuing inwards.