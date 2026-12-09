"""
Determine which updates are already in the correct order. What do you get if you add up the middle page number from those correctly-ordered updates?
"""

from functools import partial
from itertools import filterfalse, combinations
import pathlib
from typing import Iterable, Generator


filepath = pathlib.Path(__file__).parent / (__file__.removesuffix(".py") + ".txt")


def check_update(rules: list[tuple[int, int]], update: list[int]) -> bool:
    for rule in rules:
        a, b = rule
        if a in update and b in update:
            if not update.index(a) < update.index(b):
                return False

    return True


def check_updates(
    rules: list[tuple[int, int]], updates: list[list[int]]
) -> Iterable[list[int]]:
    return filter(partial(check_update, rules), updates)


def reorder_updates(
    rules: list[tuple[int, int]], updates: list[list[int]]
) -> Generator[list[int], None, None]:
    for update in filterfalse(partial(check_update, rules), updates):
        for i, j in combinations(range(len(update)), 2):
            a, b = update[i], update[j]
            if (b, a) in rules:
                update[i], update[j] = b, a

        yield update


def factor(updates: Iterable[list[int]]) -> int:
    return sum(update[len(update) // 2] for update in updates)


def main():
    content = filepath.read_text()
    rules = []
    updates = []
    iterator = iter(content.splitlines())

    for line in iterator:
        if not line:
            break

        rules.append(tuple(map(int, line.split("|"))))

    for line in iterator:
        updates.append([int(n) for n in line.split(",")])

    result = factor(reorder_updates(rules, updates))
    print(result)


if __name__ == "__main__":
    main()
