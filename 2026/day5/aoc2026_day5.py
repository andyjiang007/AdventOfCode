# Advent of Code 2026 - Day 5
# @author: Andy

from itertools import product
from collections import deque

def day5_pt1():
    # Using readlines()
    inputFile = open("aoc2026_day5.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = set()
    buttons = [b.strip("[]") for b in lines[0].strip().split(" ")]
    print(f"{buttons}")
    
    for n in range(1, 4):
        for combo in product(buttons, repeat = n):
            value = 0
            for button in combo:
                value = process_button(button, value)
            result.add(value)
    
    print("Day 5 P1 result: " + str(sum(result)))

    return

def process_button(button, input):
    if button == "bksp":
        return input // 10
    elif button == "oct":
        return int(f"{input:o}")
    elif "->" in button:
        [from_num, to_num] = button.split("->")
        input_str = str(input)
        input_str = input_str.replace(from_num, to_num)
        return int(input_str)
    elif "*" in button:
        input_str = button[1:]
        return input * int(input_str)
    elif "/" in button:
        input_str = button[1:]
        return input // int(input_str)
    else:
        return input * 10 + int(button)


def day5_pt2():
    # Using readlines()
    inputFile = open("aoc2026_day5.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = set()
    buttons = [b.strip("[]") for b in lines[0].strip().split(" ")]
    print(f"{buttons}")
    
    q = deque([0])
    while q:
        cur = q.popleft()
        for button in buttons:
            next_value = process_button(button, cur)
            if next_value < 0 or next_value > 9999:
                next_value = cur
            if next_value not in result:
                result.add(next_value)
                q.append(next_value)

    print("Day 5 P2 result: " + str(sum(result)))

    return


def main():
    day5_pt1()
    day5_pt2()


if __name__ == "__main__":
    main()
