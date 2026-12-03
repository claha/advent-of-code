"""Advent Of Code."""

from itertools import combinations

import aoc

grid = aoc.input_readlines()
tree_rows = [[column for column, cell in enumerate(row) if cell == "#"] for row in grid]
trees = {(row, column) for row, columns in enumerate(tree_rows) for column in columns}

# Part 1
# Count squares by looking at each pair of trees on the same row, which forms
# the top edge of a square.
answer = 0

for row, columns in enumerate(tree_rows):
    for index, left in enumerate(columns):
        for right in columns[index + 1 :]:
            side = right - left
            if (row + side, left) in trees and (row + side, right) in trees:
                answer += 1

aoc.check_part1(answer, 273)

# Part 2
# Each pair of trees can be one side of a square. Rotate the side vector in
# both directions and check that the other two corners are trees. Every square
# has four sides, so it gets counted four times.
answer = 0

for (row1, column1), (row2, column2) in combinations(trees, 2):
    row_delta = row2 - row1
    column_delta = column2 - column1

    for direction in (1, -1):
        row3 = row1 - direction * column_delta
        column3 = column1 + direction * row_delta
        row4 = row2 - direction * column_delta
        column4 = column2 + direction * row_delta

        if (row3, column3) in trees and (row4, column4) in trees:
            answer += 1

answer //= 4

aoc.check_part2(answer, 972)
