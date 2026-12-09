"""
As the search for the Chief continues, a small Elf who lives on the station tugs on your shirt; she'd like to know if you could help her with her word search (your puzzle input). She only has to find one word: XMAS.

This word search allows words to be horizontal, vertical, diagonal, written backwards, or even overlapping other words. It's a little unusual, though, as you don't merely need to find one instance of XMAS - you need to find all of them. Here are a few ways XMAS might appear, where irrelevant characters have been replaced with .:


..X...
.SAMX.
.A..A.
XMAS.S
.X....
The actual word search will be full of letters instead. For example:

MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX
In this word search, XMAS occurs a total of 18 times; here's the same word search again, but where letters not involved in any XMAS have been replaced with .:

....XXMAS.
.SAMXMS...
...S..A...
..A.A.MS.X
XMASAMX.MM
X.....XA.A
S.S.S.S.SS
.A.A.A.A.A
..M.M.M.MM
.X.X.XMASX
Take a look at the little Elf's word search. How many times does XMAS appear?
"""

from itertools import product
import pathlib


filepath = pathlib.Path(__file__).parent / (__file__.removesuffix(".py") + ".txt")


def search(data: list[str], word: str, /, *, size: tuple[int, int] = (140, 140)) -> int:
    result = 0
    directions = list(range(-1, 2))

    for index, character in enumerate(data):
        y, x = divmod(index, size[1])

        if character != word[0]:
            continue

        for i, j in product(directions, directions):
            if i == j == 0:
                continue

            for k, char in enumerate(word[1:], 1):
                if y + k * i not in range(size[0]):
                    break

                if x + k * j not in range(size[1]):
                    break

                idx = size[1] * (y + k * i) + x + k * j
                ch = data[idx]

                if ch != char:
                    break

            else:
                result += 1

    return result


def xmas(data: list[str], /, *_, size: tuple[int, int] = (140, 140)) -> int:
    result = 0
    _word = "MAS"

    def get(i, j):
        return data[size[1] * (y + i) + x + j]

    for index, character in enumerate(data):
        y, x = divmod(index, size[1])

        if y not in range(1, size[0] - 1):
            continue

        if x not in range(1, size[1] - 1):
            continue

        if character != _word[1]:
            continue

        if {_word[0], _word[2]} == {get(1, 1), get(-1, -1)} == {get(-1, 1), get(1, -1)}:
            result += 1

    return result


def main():
    content = filepath.read_text()
    data = [char for line in content.splitlines() for char in line]
    line_length = len(data) // 140

    result = xmas(data, size=(140, line_length))
    print(result)


if __name__ == "__main__":
    main()
