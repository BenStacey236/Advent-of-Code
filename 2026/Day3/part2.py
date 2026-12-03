from typing import List
import math

INPUT_FILE = "2026/Day3/input.txt"

grid: List[List[bool]] = []

with open(INPUT_FILE) as f:

    for line in f.readlines():

        row: List[bool] = []

        for cell in line:

            if cell == "#":
                row.append(True)

            if cell == ".":
                row.append(False)

        grid.append(row)

num_squares: int = 0

for spacing in range(1, min(len(grid), len(grid[0]))):
    for y in range(len(grid)):
        for x in range(len(grid[0])):

            if grid[y][x]:
                
                straight_square = True
                for x1, y1 in [(x + spacing, y), (x, y + spacing), (x + spacing, y + spacing)]:
                    
                    if x1 >= len(grid[0]) or y1 >= len(grid) or not grid[y1][x1]:
                        straight_square = False
                        break

                if straight_square:
                    num_squares += 1

                for rotation in range(1, spacing):
                    rotated_square = True

                    for x2, y2 in [(x + spacing - rotation, y + rotation), (x - rotation, y + spacing - rotation), (x + spacing - (2*rotation), y + spacing)]:

                        if x2 < 0 or x2 >= len(grid[0]) or y2 >= len(grid) or not grid[y2][x2]:
                            rotated_square = False

                    if rotated_square:
                        num_squares += 1

print(f"Total number of squares: {num_squares}")