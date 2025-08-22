import random

from cses import missing_number as solution


def test_num_5():
    n = 5
    numbers = list(range(1, n + 1))
    random.shuffle(numbers)

    *numbers, expected = numbers
    result = solution.main(n, numbers)
    assert result == expected
