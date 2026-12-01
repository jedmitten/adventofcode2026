from pathlib import Path


def input_path(caller_file: str, name: str = "input.txt") -> Path:
    return Path(caller_file).resolve().parent / name
