from cses import increasing_array as solution


def test_small():
    n = 5
    numbers = [3, 2, 5, 1, 7]
    expected = 5

    result = solution.main(n, numbers)
    assert result == expected
