from day03_2026 import Solution
from pyutil.fileio import file_lines
from pyutil.strings import partition


def test_part1():
    # "For example, each of these small maps contains one square"
    for grid in partition(file_lines("2026/input/03_TEST.txt")):
        assert Solution().computeDay(grid, 1) == 1
    # "These maps contain two squares"
    for grid in partition(file_lines("2026/input/03_TEST2.txt")):
        assert Solution().computeDay(grid, 1) == 2
    assert Solution().computeDay(file_lines("2026/input/03_TEST3.txt"), 1) == 5
    assert Solution().computeDay(file_lines("2026/input/03_TEST4.txt"), 1) == 30


def ignore_test_part2():
    assert Solution().computeDay(file_lines("2026/input/03_TEST.txt"), 2) == -1
