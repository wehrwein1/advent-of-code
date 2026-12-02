from collections import Counter
from typing import List
from pyutil.fileio import file_lines


class Solution:

    WAYPOINTS = "roygbv"  # circular buffer

    def computeDay(self, lines: List[str], part: int):
        program = lines[0]
        if part == 2:
            # rearrange for max distance
            counts = Counter(program)
            max_distance_order = "r" + "".join(reversed(self.WAYPOINTS[1:]))
            modified_program = ""
            for char in max_distance_order:
                modified_program += char * counts[char]
            program = modified_program
        return self.run(program)

    def run(self, program: str) -> int:
        # print(f"{program=}")
        sum_distance = 0
        i, distance = 0, 0
        if program[0] == "r":
            distance = len(self.WAYPOINTS)
        sum_distance += distance
        last_step = None
        for step in program:
            i, distance = self.distance(i, self.WAYPOINTS, last_step, step)
            # print(f" {i=} {last_step=} {step=} {distance=}")
            sum_distance += distance
            last_step = step
        return sum_distance

    def distance(self, i: int, waypoints: str, last_step: str, step: str) -> int:
        n = len(waypoints)
        distance = 0
        # same character case
        if last_step == step:
            i = (i + 1) % n
            distance += 1
        while waypoints[i] != step:
            i = (i + 1) % n
            distance += 1
        return i, distance


# bootstrap
def main():
    print(f"part 1: {Solution().computeDay(file_lines('2026/input/02_INPUT.txt'), 1)}")
    print(f"part 2: {Solution().computeDay(file_lines('2026/input/02_INPUT.txt'), 2)}")


if __name__ == "__main__":
    main()
