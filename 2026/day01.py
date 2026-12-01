# Advent of Code
# Year 2026, day 1

import fileinput
from collections import Counter
import math

def get_input():
    data = list(filter(None, (s.removesuffix('\n') for s in fileinput.input())))
    data = [int(x) for x in data]
    return data


def part1(data):
    return math.prod(x for x, _ in Counter(data).most_common(3))


def part2(data):
    return math.prod(x for x, _ in Counter(data).most_common()[:-4:-1])


if __name__ == "__main__":
    indata = get_input()

    print("--- Part One ---")
    print(part1(indata))

    print("--- Part Two ---")
    print(part2(indata))
