def prism_detector(grid: list[str], pattern: str):
    if not grid or not pattern:
        return []
    dirs = [
        (0, 1, "H"),
        (0, -1, "H-"),
        (1, 0, "V"),
        (-1, 0, "V-"),
        (1, 1, "D1"),
        (-1, -1, "D1-"),
        (1, -1, "D2"),
        (-1, 1, "D2-"),
    ]
    rows, n = len(grid), len(pattern)
    res = []
    for r in range(rows):
        for c in range(len(grid[r])):
            for dr, dc, code in dirs:
                end_r, end_c = r + dr * (n - 1), c + dc * (n - 1)
                if 0 <= end_r < rows and 0 <= end_c < len(grid[end_r]):
                    if all(
                        0 <= c + dc * k < len(grid[r + dr * k])
                        and grid[r + dr * k][c + dc * k] == pattern[k]
                        for k in range(n)
                    ):
                        res.append((r, c, code))
    return res


# Write a function that searches for all occurrences of a target word pattern within a 2D grid of characters in all 8 cardinal and diagonal directions.

# The directions and their `(drow, dcol)` codes are:
# - (0, 1) -> "H" (Horizontal right)
# - (0, -1) -> "H-" (Horizontal left)
# - (1, 0) -> "V" (Vertical down)
# - (-1, 0) -> "V-" (Vertical up)
# - (1, 1) -> "D1" (Diagonal down-right)
# - (-1, -1) -> "D1-" (Diagonal up-left)
# - (1, -1) -> "D2" (Diagonal down-left)
# - (-1, 1) -> "D2-" (Diagonal up-right)

# The function should:
# - Take a grid of strings `grid` (which may be rectangular; row count and row length do not need to match) and a target string `pattern` (whose length does not need to match the grid dimensions).
# - Return a list of tuples `(row, col, direction_code)` for each match, where `row` is the row index and `col` is the column index of the first character.
# - Return an empty list `[]` if either `grid` or `pattern` is empty.