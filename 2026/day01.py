import math
from collections import Counter

from file_utils import file_reader


def find_3_x_common(ids: list[int], is_last: bool = True) -> int:
    data: Counter[int] = Counter(ids)
    return math.prod(sorted(data, key=lambda k: data[k], reverse=is_last)[:3])


test_case = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

SOLUTION_INPUT = file_reader.read_ints_from_file('input/day01.txt')

assert 186276 == find_3_x_common(
    [int(line) for line in test_case.splitlines() if line.strip()],
)
assert 193050 == find_3_x_common(
    [int(line) for line in test_case.splitlines() if line.strip()],
    False,
)
assert 16309368 == find_3_x_common(SOLUTION_INPUT)
assert 60294190 == find_3_x_common(SOLUTION_INPUT, False)
