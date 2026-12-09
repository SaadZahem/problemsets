"""
The unusual data (your puzzle input) consists of many reports, one report per line. Each report is a list of numbers called levels that are separated by spaces. For example:

7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9
This example data contains six reports each containing five levels.

The engineers are trying to figure out which reports are safe. The Red-Nosed reactor safety systems can only tolerate levels that are either gradually increasing or gradually decreasing. So, a report only counts as safe if both of the following are true:

The levels are either all increasing or all decreasing.
Any two adjacent levels differ by at least one and at most three.
In the example above, the reports can be found safe or unsafe by checking those rules:

7 6 4 2 1: Safe because the levels are all decreasing by 1 or 2.
1 2 7 8 9: Unsafe because 2 7 is an increase of 5.
9 7 6 2 1: Unsafe because 6 2 is a decrease of 4.
1 3 2 4 5: Unsafe because 1 3 is increasing but 3 2 is decreasing.
8 6 4 4 1: Unsafe because 4 4 is neither an increase or a decrease.
1 3 6 7 9: Safe because the levels are all increasing by 1, 2, or 3.
So, in this example, 2 reports are safe.

Analyze the unusual data from the engineers. How many reports are safe?
"""

from itertools import pairwise
from math import copysign
import pathlib
import sys


filepath = pathlib.Path(__file__).parent / "day2.txt"


def check_report(levels: list[int], *, debug: bool = False) -> tuple[bool, int]:
    order = 0

    for i, (x, y) in enumerate(pairwise(levels)):
        if (
            not 1 <= abs(x - y) <= 3
            or order
            and copysign(1, order) != copysign(1, x - y)
        ):
            if debug:
                print(levels, "UNSAFE", i)
            return False, i

        order = x - y

    if debug:
        print(levels, "SAFE")
    return True, -1


def nsafe(reports: list[list[int]], *, use_dampener=False) -> int:
    safe: list[list[int]] = []
    unsafe: list[tuple[list[int], int]] = []

    for levels in reports:
        result, index = check_report(levels)
        if result:
            safe.append(levels)
        else:
            unsafe.append((levels, index))

    if not use_dampener:
        return len(safe)

    for levels, i in unsafe:
        for j in range(i + 2):
            copied = levels.copy()
            copied.pop(j)

            result, _ = check_report(copied, debug=False)
            if result:
                safe.append(levels)
                break

    return len(safe)


def main():
    content = filepath.read_text()
    reports = [[int(n) for n in line.split()] for line in content.splitlines()]

    result = nsafe(reports, use_dampener=bool("-d" in sys.argv))
    print(result)


if __name__ == "__main__":
    main()
    quit()

    # report = [13, 25, 28, 30, 33]
    # print(report.pop(-~0), report)
    # print(check_report(report))
