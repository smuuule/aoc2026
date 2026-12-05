import argparse
import re
from collections.abc import Callable, Sequence
from pathlib import Path

Point = tuple[int, int]

DIRS4 = ((0, 1), (1, 0), (0, -1), (-1, 0))
DIRS8 = tuple((dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)


def read_input(day: int, example: bool = False) -> str:
    suffix = "_example" if example else ""
    return (Path(__file__).parents[2] / "inputs" / f"day{day:02d}{suffix}.txt").read_text()


def run(day: int, part1: Callable[[str], int], part2: Callable[[str], int]) -> None:
    parser = argparse.ArgumentParser(description=f"Advent of Code day {day}")
    parser.add_argument("part", nargs="?", type=int, choices=(1, 2), help="run only part 1 or 2")
    parser.add_argument("-e", "--example", action="store_true", help="use the example input")
    args = parser.parse_args()
    text = read_input(day, example=args.example)
    if args.part != 2:
        print("part 1:", part1(text))
    if args.part != 1:
        print("part 2:", part2(text))


def lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def ints(text: str) -> list[int]:
    return [int(n) for n in re.findall(r"-?\d+", text)]


def chunks(seq: Sequence, n: int) -> list:
    return [seq[i : i + n] for i in range(0, len(seq), n)]


def manhattan(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def neighbors4(p: Point) -> list[Point]:
    return [(p[0] + dr, p[1] + dc) for dr, dc in DIRS4]


def neighbors8(p: Point) -> list[Point]:
    return [(p[0] + dr, p[1] + dc) for dr, dc in DIRS8]


class Grid:
    def __init__(self, rows: list[str]):
        self.rows = rows
        self.height = len(rows)
        self.width = len(rows[0]) if rows else 0

    @classmethod
    def parse(cls, text: str) -> "Grid":
        return cls(lines(text))

    def __getitem__(self, p: Point) -> str:
        if not self.within(p):
            raise KeyError(p)
        return self.rows[p[0]][p[1]]

    def get(self, p: Point, default: str = " ") -> str:
        return self[p] if self.within(p) else default

    def set(self, p: Point, char: str) -> None:
        r, c = p
        self.rows[r] = self.rows[r][:c] + char + self.rows[r][c + 1 :]

    def within(self, p: Point) -> bool:
        r, c = p
        return 0 <= r < self.height and 0 <= c < self.width

    def find(self, char: str) -> list[Point]:
        return [(r, c) for r, row in enumerate(self.rows) for c, x in enumerate(row) if x == char]

    def neighbors4(self, p: Point) -> list[Point]:
        return [q for q in neighbors4(p) if self.within(q)]

    def neighbors8(self, p: Point) -> list[Point]:
        return [q for q in neighbors8(p) if self.within(q)]

    def __str__(self) -> str:
        return "\n".join(self.rows)
