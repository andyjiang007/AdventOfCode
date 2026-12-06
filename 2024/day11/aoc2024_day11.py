# Advent of Code 2024 - Day 11
# @author: Andy

import copy
from functools import lru_cache


def day11_pt1():
    # Using readlines()
    inputFile = open("aoc2024_day11.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    curStones = lines[0].strip().split(" ")
    for i in range(25):
        newStones = []
        for stone in curStones:
            if stone == "0":
                newStones.append("1")
            elif len(stone) % 2 == 0:
                mid = len(stone) // 2
                firstStone = stone[:mid]
                secondStone = str(int(stone[mid:]))
                newStones.append(firstStone)
                newStones.append(secondStone)
            else:
                newStones.append(str(int(stone) * 2024))
        # print(f"{len(newStones)=}")
        curStones = copy.deepcopy(newStones)

    result = len(curStones)
    print("Day 11 P1 result: " + str(result))

    return


@lru_cache(None)
def split_stones(stones, splits):
    if not stones:
        return 0
    stone, *rest = stones
    return split_stone(stone, splits) + split_stones(tuple(rest), splits)


@lru_cache(None)
def split_stone(stone, splits):
    if splits == 0:
        return 1
    if stone == 0:
        return split_stone(1, splits - 1)
    s = str(stone)
    if len(s) % 2 == 0:
        half1, half2 = int(s[: len(s) // 2]), int(s[len(s) // 2 :])
        return split_stones((half1, half2), splits - 1)
    else:
        return split_stone(stone * 2024, splits - 1)


def day11_pt2():
    # Using readlines()
    inputFile = open("aoc2024_day11.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    originalStones = list(map(int, lines[0].strip().split(" ")))

    result = split_stones(tuple(originalStones), 75)

    print("Day 11 P2 result: " + str(result))

    return


def main():
    day11_pt1()
    day11_pt2()


if __name__ == "__main__":
    main()
