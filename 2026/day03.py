from file_utils import file_reader
from utils.IntPoint import IntPoint


def count_squares(grid: list[str]) -> int:
    counter: int = 0
    for y, line in enumerate(grid):
        indexes = [i for i, c in enumerate(line) if c == "#"]
        for i in range(len(indexes) - 1):
            for j in range(i + 1, len(indexes)):
                dist_x = indexes[j] - indexes[i]
                if y + dist_x < len(grid):
                    p3 = grid[y + dist_x][indexes[i]]
                    p4 = grid[y + dist_x][indexes[j]]
                    if p3 == "#" and p4 == "#":
                        counter += 1
    return counter


def count_squares_rotated(grid: list[str]) -> int:
    points = [IntPoint(x, y)
        for y, line in enumerate(grid)
        for x, c in enumerate(line) if c == "#"]

    point_set = set(points)
    counter = 0
    for a in range(len(points) - 1):
        for b in range(a + 1, len(points)):
            p1 = points[a]
            p2 = points[b]
            dist_x = p2.x - p1.x
            dist_y = p2.y - p1.y
            if (dist_x > 0 and dist_y >= 0
                    and IntPoint(p2.x - dist_y, p2.y + dist_x) in point_set
                    and IntPoint(p1.x - dist_y, p1.y + dist_x) in point_set):
                counter += 1

    return counter


test_case_1 = """#...#
.....
.....
.....
#...#"""

test_case_2 = """#.###
.##.#
##.##
.#.#.
.##.#"""

test_case_3 = """.....
.....
.##..
.##..
....."""

test_case_4 = """#..#
.##.
.##.
#..#"""

test_case_5 = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""

test_case_6 = """#.#.#
.....
#.#.#
.....
#.#.#"""

test_case_7 = """#####
#####
#####
#####
#####"""

test_case_8 = """.#...
....#
.....
#....
...#."""

test_case_9 = """....#..
.......
#......
.......
......#
.......
..#...."""

test_case_10 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""

test_case_11 = """#.###
.##.#
##.##
.#.#.
.##.#"""

test_case_12 = """#######
#######
#######
#######
#######
#######
#######"""

assert 1 == count_squares(test_case_1.split("\n"))
assert 1 == count_squares(test_case_2.split("\n"))
assert 1 == count_squares(test_case_3.split("\n"))
assert 2 == count_squares(test_case_4.split("\n"))
assert 2 == count_squares(test_case_5.split("\n"))
assert 5 == count_squares(test_case_6.split("\n"))
assert 30 == count_squares(test_case_7.split("\n"))

assert 1 == count_squares_rotated(test_case_1.split("\n"))
assert 1 == count_squares_rotated(test_case_8.split("\n"))
assert 1 == count_squares_rotated(test_case_9.split("\n"))
assert 6 == count_squares_rotated(test_case_10.split("\n"))
assert 5 == count_squares_rotated(test_case_11.split("\n"))
assert 196 == count_squares_rotated(test_case_12.split("\n"))

SOLUTION_INPUT = file_reader.read_str_from_file('input/day03.txt')
assert 392 == count_squares(SOLUTION_INPUT)
assert 1976 == count_squares_rotated(SOLUTION_INPUT)
