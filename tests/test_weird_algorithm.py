from cses import weird_algorithm as solution


def test_num_3():
    result = solution.main(3)
    expected = [3, 10, 5, 16, 8, 4, 2, 1]
    assert result == expected
