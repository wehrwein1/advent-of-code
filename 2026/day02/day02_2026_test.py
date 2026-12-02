from day02_2026 import Solution
from pyutil.fileio import file_lines


def test_part1():
    assert Solution().computeDay(["obbvb"], 1) == 16
    assert Solution().computeDay(["roygbv"], 1) == 11
    assert Solution().computeDay(["vbgyor"], 1) == 30
    assert Solution().computeDay(["vvvvvv"], 1) == 35


def test_part2():
    assert Solution().computeDay(["vrvbvg"], 2) == 33
    assert Solution().computeDay(["groovyyoyo"], 2) == 55
    assert Solution().computeDay(["roygbvroygbvroygbv"], 2) == 103
