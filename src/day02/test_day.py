from day02 import solve

INPUT = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]

def test_get_score():
    assert solve.get_score(dest="o") == 1
    assert solve.get_score(src="o", dest="b") == 3
    assert solve.get_score(src="r", dest="r") == 6

def test_assign_score():
    assert solve.assign_score(INPUT[0]) == [
        (0, "r", "o", 1),
        (1, "o", "b", 3),
        (2, "b", "b", 6),
        (3, "b", "v", 1),
        (4, "v", "b", 5),
    ]

def test_part1():
    assert solve.part1(INPUT[0]) == 16
    assert solve.part1(INPUT[1]) == 11
    assert solve.part1(INPUT[2]) == 30
    assert solve.part1(INPUT[3]) == 35

def test_make_max_order():
    assert solve.make_max_order("rybryb") == "rrbbyy"

def test_part2():
    assert solve.part2("rybryb") == 32
