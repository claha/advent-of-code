"""Advent Of Code."""

from collections import Counter

import aoc

colors = "roygbv"
program = aoc.input_read()

# Part 1
position = 0
answer = 0

for color in program:
    target = colors.index(color)
    distance = (target - position) % len(colors) or len(colors)
    position += distance
    answer += distance

aoc.check_part1(answer, 3883)

# Part 2
counts = Counter(program)
position = 0
answer = 0

while any(counts.values()):
    best_color = ""
    best_distance = 0

    for color in colors:
        if counts[color] == 0:
            continue

        target = colors.index(color)
        distance = (target - position) % len(colors) or len(colors)
        if distance > best_distance:
            best_color = color
            best_distance = distance

    counts[best_color] -= 1
    position += best_distance
    answer += best_distance

aoc.check_part2(answer, 6367)
