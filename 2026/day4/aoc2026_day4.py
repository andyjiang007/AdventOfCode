# Advent of Code 2026 - Day 4
# 12/7/2026
# @author: Andy

def day4_pt1():
    # Using readlines()
    inputFile = open("aoc2026_day4.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    lines = [line.strip() for line in lines]
    
    def covers(line, base: str):
        base_len = len(base)
        base_fill = list(base)
        for i in range(len(line)):
            char = line[i]
            if char == "?":
                continue
            k = i % base_len
            if base_fill[k] == "?":
                base_fill[k] = char
            elif base_fill[k] != char:
                return False
        print(f"{line}\tcovered by\t{base_fill}")
        return True

    for line in lines:
        for length in range(1, len(line) + 1):
            base = line[0:length]
            # print(f"base:{base}")
            if covers(line, base):
                result += length
                break

    print("Day 4 P1 result: " + str(result))

    return


def day4_pt2():
    # Using readlines()
    inputFile = open("aoc2026_day4.txt", "r", encoding="UTF-8")
    lines = inputFile.readlines()
    inputFile.close()

    result = 0
    lines = [line.strip() for line in lines]
    
    def covers(line, base: str):
        base_len = len(base)
        base_fill = list(base)
        for i in range(len(line)):
            char = line[i]
            if char == "?":
                continue
            k = i % base_len
            if base_fill[k] == "?":
                base_fill[k] = char
            elif base_fill[k] != char:
                return False
        print(f"{line}\tcovered by\t{base_fill}")
        return True

    one_long_line = "".join(lines)
    for length in range(1, len(one_long_line) + 1):
        base = one_long_line[0:length]
        # print(f"base:{base}")
        if covers(one_long_line, base):
            result += length
            break

    print("Day 4 P2 result: " + str(result))

    return


def main():
    day4_pt1()
    day4_pt2()


if __name__ == "__main__":
    main()
