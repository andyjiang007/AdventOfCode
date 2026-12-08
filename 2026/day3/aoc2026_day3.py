# -*- coding: utf-8 -*-
"""
Created on 12/7/2026

@author: Andy
"""

import re


def day3_pt1():
    # Using readlines()
    inputFile = open("aoc2026_day3.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    row = len(lines)
    col = len(lines[0]) - 1 # skipping last line
    print(f"rows:{row} \tcols:{col}")
    
    for r in range(row):
        for c in range(col):
            # print(f"r:{r} \tc:{c}")
            if lines[r][c] == "#":
                largest_length = min(col - c, row - r)
                for length in range(1, largest_length):
                    right_most = c + length
                    down_most = r + length
                    if lines[r][right_most] == "#" and lines[down_most][c] == "#" and lines[down_most][right_most] == "#":
                        # print(f"Square found: ({r}, {c})\t({down_most}, {right_most})")
                        result += 1
            

    print("Day 3 P1 result: " + str(result))

    return


def day3_pt2():
    # Using readlines()
    inputFile = open("aoc2026_day3.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    row = len(lines)
    col = len(lines[0]) - 1 # skipping last line
    print(f"rows:{row} \tcols:{col}")
    
    for r in range(row):
        for c in range(col):
            # print(f"r:{r} \tc:{c}")
            if lines[r][c] == "#":
                for dx in range(-row, row):
                    for dy in range(-col, col):
                        if dx == 0 and dy == 0:
                            continue
                        pt1x = r + dx
                        pt1y = c + dy
                        for px, py in ((-dy, dx), (dy, -dx)):
                            pt2x = r + px
                            pt2y = c + py
                            pt3x = pt1x + px
                            pt3y = pt1y + py
                            if pt1x >= row or pt1x < 0 or pt2x >= row or pt2x < 0 or pt3x >= row or pt3x < 0:
                                continue
                            if pt1y >= col or pt1y < 0 or pt2y >= col or pt2y < 0 or pt3y >= col or pt3y < 0:
                                continue
                            if lines[pt1x][pt1y] == "#" and lines[pt2x][pt2y] == "#" and lines[pt3x][pt3y] == "#":
                                pts = sorted([(r, c), (pt1x, pt1y), (pt2x, pt2y), (pt3x, pt3y)])
                                if (r, c) == pts[0] and (pt1x, pt1y) == pts[1]:
                                    print(f"Square found: ({r}, {c})\t({pt3x}, {pt3y})")
                                    result += 1

    print("Day 3 P2 result: " + str(result))


def main():
    day3_pt1()
    day3_pt2()


if __name__ == "__main__":
    main()
