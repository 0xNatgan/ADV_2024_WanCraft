def count_x_mas(grid):
    rows = len(grid)
    cols = len(grid[0])
    total = 0

    for r in range(1, rows - 1):       # skip first/last rows
        for c in range(1, cols - 1):   # skip first/last cols
            if grid[r][c] == 'A':
                # get diagonals
                diag1 = grid[r-1][c-1] + 'A' + grid[r+1][c+1]
                diag2 = grid[r-1][c+1] + 'A' + grid[r+1][c-1]

                # check if both diagonals form MAS or SAM
                if (diag1 in ("MAS", "SAM")) and (diag2 in ("MAS", "SAM")):
                    total += 1
    return total


def get_grid(path):
    with open(path) as f:
        return [line.strip() for line in f]


# Example usage:
grid = get_grid("xmas.txt")
print(count_x_mas(grid))
