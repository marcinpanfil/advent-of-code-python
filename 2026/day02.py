from file_utils import file_reader
from collections import Counter


def run_program(program: str) -> int:
    dist = 0
    cur = 0
    for c in program:
        idx = waypoint.index(c)
        dist += (idx - cur - 1) % len(waypoint) + 1
        cur = idx
    return dist


def run_program_rearranged(program: str) -> int:
    counts = Counter(program)
    waypoint_available = [w for w in waypoint if w in program]
    total = 0
    for w in waypoint_available:
        total += counts[w] * 6
    if len(waypoint_available) == 1 and waypoint_available[0] == "r":
        return total
    last_item = (waypoint.index(waypoint_available[1])
                 if len(waypoint_available) > 1
                 else waypoint.index(waypoint_available[0]))
    return total - 6 + last_item


waypoint = "roygbv"

test_cases_1 = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35}
for p, r in test_cases_1.items():
    assert r == run_program(p)

test_cases_2 = {
    "rybryb": 32, "vrvbvg": 33, "groovyyoyo": 55, "roygbvroygbvroygbv": 103,
    "vvvvvv": 35, "rrr": 18,
}
for p, r in test_cases_2.items():
    assert r == run_program_rearranged(p)

SOLUTION_INPUT = file_reader.read_one_line_str_from_file('input/day02.txt')
assert 3660 == run_program(SOLUTION_INPUT)
assert 6067 == run_program_rearranged(SOLUTION_INPUT)
