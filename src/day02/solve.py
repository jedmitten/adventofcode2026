# for each value, capture the length to travel to that letter
# roygbv


from common import file, reader


def read_input() -> str:
    return reader.line(file.input_path(__file__))


def get_score(dest, src="r") -> int:
    s = "roygbv"
    start_idx = s.index(src) + 1
    cnt = 1

    while s[start_idx % len(s)] != dest:
        start_idx += 1
        cnt += 1
    return cnt


def assign_score(input: str) -> tuple[int, str, int]:
    out = []
    
    for i in list(range(len(input))):  # drop the 0th index
        if i == 0:
            c = "r"
        else:
            c = input[i-1]
        dst = input[i]
        score = get_score(src=c, dest=dst)
        out.append((i, c, dst, score))
    return out

def part1(input):
    scores = assign_score(input)
    total = 0
    for _, _, _, score in scores:
        total += score
    return total

def make_max_order(input) -> list[str]:
    out = []
    seen = []
    for c in "rvbgyo":
        for i in range(len(input)):
            if input[i] == c and i not in seen:
                out.append(input[i])
                seen.append(i)
    return "".join(out)

def part2(input):
    # now order so that each step is the max value
    # starting at r ,the max distance is r
    reordered = make_max_order(input)
    scores = assign_score(reordered)
    total = 0
    for _, _, _, score in scores:
        total += score
    return total

if __name__ == "__main__":
    print(f"part1: {part1(read_input())}")
    print(f"part2: {part2(read_input())}")
