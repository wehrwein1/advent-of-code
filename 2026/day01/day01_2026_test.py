from day01_2026 import Solution
from pyutil.fileio import file_lines


def test_part1():
    assert Solution().computeDay(file_lines("2026/input/01_TEST.txt"), 1) == 186276


def test_part2():
    assert Solution().computeDay(file_lines("2026/input/01_TEST.txt"), 2) == 193050
