def island_matrix_counter(matrix: list[list[str]]) -> int:
    if not matrix or not matrix[0]:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    def sink(r: int, c: int) -> None:
        if 0 <= r < rows and 0 <= c < cols and matrix[r][c] == "1":
            matrix[r][c] = "0"
            sink(r + 1, c)
            sink(r - 1, c)
            sink(r, c + 1)
            sink(r, c - 1)
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == "1":
                islands += 1
                sink(r, c)
    return islands

# Write a function island_matrix_counter(matrix) that receives a 2D matrix containing "1" and "0" string values and returns the total number of islands.

# An island is a group of connected "1" cells. Cells are considered connected only when they are directly adjacent horizontally (left, right) or vertically (up, down). Diagonal cells do not count as connected.

# Requirements:
# - "1" represents land.
# - "0" represents water.
# - Count each separate island exactly once.
# - An empty matrix (or matrix with no rows) should return 0.
# - DFS/BFS traversal or matrix mutation can be used to explore each complete island.