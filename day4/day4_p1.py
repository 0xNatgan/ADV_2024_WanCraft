from pathlib import Path

def count_xmas(grid):
    rows = len(grid)
    cols = len(grid[0])
    target = "XMAS"
    directions = [
        (0, 1), (0, -1), (1, 0), (-1, 0),
        (1, 1), (1, -1), (-1, 1), (-1, -1)
    ]

    total = 0

    for r in range(rows):
        for c in range(cols):
            for dr, dc in directions:
                if 0 <= r + 3 * dr < rows and 0 <= c + 3 * dc < cols:
                    word = ''.join(grid[r + i * dr][c + i * dc] for i in range(4))
                    if word == target:
                        total += 1
    return total

def get_grid(path: Path):
    with open(path) as file:
        return [line.strip() for line in file]

print(count_xmas(get_grid('xmas.txt')))

