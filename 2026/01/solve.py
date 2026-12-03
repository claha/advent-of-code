"""Advent Of Code."""

from collections import Counter

import aoc

numbers = [int(number) for number in aoc.input_readlines()]

# Part 1
counts = Counter(numbers)

answer = 1
for number, _ in counts.most_common(3):
    answer *= number

aoc.check_part1(answer, 145344468)

# Part 2
answer = 1
for number, _ in sorted(counts.items(), key=lambda item: item[1])[:3]:
    answer *= number

aoc.check_part2(answer, 11290448)
