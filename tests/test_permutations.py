from itertools import pairwise

from cses import permutations as solution


def test_num_5():
    n = 5
    result = solution.main(n) or []

    assert len(result) == n
    for x, y in pairwise(result):
        assert abs(x - y) != 1


def test_num_3():
    n = 3
    expected = None
    result = solution.main(n)
    assert result == expected
