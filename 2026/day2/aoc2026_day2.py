# -*- coding: utf-8 -*-
"""
Created on 12/6/2026

@author: Andy
"""

from collections import Counter

def day2_pt1():
    # Using readlines()
    inputFile = open("aoc2026_day2.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    PATTERN = "roygbv"
    PATTERN_STRING = PATTERN + PATTERN
    lastChar = 'x' 
    # lines = ["roygbv"]
    for char in lines[0]:
        # print(char)
        if lastChar == 'x':
            start = 0
        else:
            start = PATTERN_STRING.find(lastChar)
        # print(f"start: {start}")
        next = PATTERN_STRING.find(char, start + 1)
        # print(f"next: {next}")
        result += next - start
        lastChar = char

    print("Day 2 P1 result: " + str(result))

    return


def day2_pt2():
    # Using readlines()
    inputFile = open("aoc2026_day2.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    REVERSE_PATTERN = "rvbgyo"
    PATTERN_INDEX = {ch: i for i, ch in enumerate("roygbv")}
    # lines = ["roygbvroygbvroygbv"]
    counter = Counter(lines[0])
    # print(counter)
    current = 0
    for char in REVERSE_PATTERN:
        if counter[char] == 0:
            continue
        target = PATTERN_INDEX[char]
        firstStep = (target - current - 1) % 6 + 1
        loops = (counter[char] - 1) * 6
        result += firstStep + loops
        current = target

    print("Day 2 P2 result: " + str(result))

    return


def main():
    day2_pt1()
    day2_pt2()


if __name__ == "__main__":
    main()
