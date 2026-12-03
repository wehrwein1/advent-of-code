from typing import List
from pyutil.fileio import file_lines
from pyutil.cardinal_direction import Direction
from pyutil.grids import row_count, col_count, find_neighbors
from pyutil.cardinal_direction import Direction


class Solution:
    def computeDay(self, lines: List[str], part: int):
        if part == 2:
            raise SystemError("not implemented")
        grid = lines
        rows, cols = row_count(grid), col_count(grid)
        square_count = 0
        max_side_length = max(rows, cols)
        FROM_TOP_LEFT = [Direction.East, Direction.SouthEast, Direction.South]
        for walk_distance in range(1, max_side_length):  # check each size
            for r in range(0, rows - 1):
                for c in range(0, cols - 1):
                    # check each point
                    corners = [(r, c)]
                    corners += find_neighbors(
                        grid,
                        r,
                        c,
                        searchDirections=FROM_TOP_LEFT,
                        walk_distance=walk_distance,
                    )
                    if not len(corners) == 4:
                        break
                    is_square = all([grid[r][c] == "#" for (r, c) in corners])
                    square_count += 1 if is_square else 0
        return square_count


# bootstrap
def main():
    print(f"part 1: {Solution().computeDay(file_lines('2026/input/03_INPUT.txt'), 1)}")
    # print(f"part 2: {Solution().computeDay(file_lines('2026/input/03_INPUT.txt'), 2)}")


if __name__ == "__main__":
    main()
