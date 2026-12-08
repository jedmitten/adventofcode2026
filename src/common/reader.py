from pathlib import Path

def lines(path: Path) -> list[str]:
    return path.read_text().splitlines()

def line(path: Path) -> str:
    return lines(path)[0]

def ints(path: Path) -> list[int]:
    return [int(x) for x in lines(path)]

def grid(path: Path) -> list[list[str]]:
    return [list(row) for row in lines(path)]
