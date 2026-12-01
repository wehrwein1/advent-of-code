from collections import Counter
from typing import List
from pyutil.fileio import file_lines
from pyutil.ints import product


class Solution:
    def computeDay(self, lines: List[str], part: int):
        id_numbers = [int(x) for x in lines]
        counts = Counter(id_numbers)
        if part == 1:
            return product(id for id, _ in counts.most_common(3))
        elif part == 2:
            n = 3
            return product(id for id, _ in counts.most_common()[: -n - 1 : -1])


# bootstrap
def main():
    print(f"part 1: {Solution().computeDay(file_lines('2026/input/01_INPUT.txt'), 1)}")
    print(f"part 2: {Solution().computeDay(file_lines('2026/input/01_INPUT.txt'), 2)}")


if __name__ == "__main__":
    main()
