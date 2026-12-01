# day 1 solution file
from collections import Counter

from common import reader, file


def solve1(rows: list[str]) -> int:
    cntr = Counter()
    cntr.update(rows)
    out = 1
    for t in cntr.most_common(3):
        out *= int(t[0])
    return out

def solve2(rows: list[str]) -> int:
    cntr = Counter()
    cntr.update(rows)
    out = 1
    sorted_count = sorted(cntr.items(), key=lambda pair: pair[1])
    for i in range(3):
        print(f"{sorted_count[i][0]=}")
        out *= int(sorted_count[i][0])
    return out

if __name__ == "__main__":
    rows = reader.lines(file.input_path(__file__))
    print(solve1(rows))
    print(solve2(rows))
