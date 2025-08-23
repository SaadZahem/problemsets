from cses import repetitions as solution


def test_small():
    result = solution.main("ATTCGGGA")
    expected = 3
    assert result == expected
