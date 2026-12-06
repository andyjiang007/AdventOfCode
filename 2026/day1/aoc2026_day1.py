# -*- coding: utf-8 -*-
"""
Created on 12/6/2026

@author: Andy
"""

from collections import Counter


def day1_pt1():
    # Using readlines()
    inputFile = open("aoc2026_day1.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    nums = []

    for line in lines:
        # print(line)
        num = int(line)
        # print(f"{num=}")
        nums.append(num)

    #print(f"{nums=}")
    counts = Counter(nums)
    result = [number for number, freq in counts.most_common(3)]
    print(f"Most frequent numbers: {result}")
    result = result[0] * result[1] * result[2]
    print("Day 1 P1 result: " + str(result))

    return


def day1_pt2():
    # Using readlines()
    inputFile = open("aoc2026_day1.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    nums = []

    for line in lines:
            # print(line)
            num = int(line)
            # print(f"{num=}")
            nums.append(num)
    
    #print(f"{nums=}")
    counts = Counter(nums)
    result = [number for number, freq in counts.most_common()[-1:-4:-1]]
    print(f"Least frequent numbers: {result}")
    result = result[0] * result[1] * result[2]

    print("Day 1 P2 result: " + str(result))

    return


def main():
    day1_pt1()
    day1_pt2()


if __name__ == "__main__":
    main()
