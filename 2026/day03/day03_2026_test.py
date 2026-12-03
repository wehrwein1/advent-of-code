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
    # "For example, these maps each contain one square:"
    for grid in partition(file_lines("2026/input/03_TESTz_pt2_1.txt")):
        assert Solution().computeDay(grid, 2) == 1
    # "These maps each contain 6 squares (four small squares, a medium square, and a large square)"
    for grid in partition(file_lines("2026/input/03_TESTz_pt2_2.txt")):
        assert Solution().computeDay(grid, 2) == 6
    assert Solution().computeDay(file_lines("2026/input/03_TESTz_pt2_3.txt"), 2) == 5
    assert Solution().computeDay(file_lines("2026/input/03_TESTz_pt2_4"), 2) == 196
