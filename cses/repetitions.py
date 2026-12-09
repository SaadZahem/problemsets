r"""
You are given a DNA sequence: a string consisting of characters A, C, G, and T. Your task is to find the longest repetition in the sequence. This is a maximum-length substring containing only one type of character.
Input
The only input line contains a string of n characters.
Output
Print one integer: the length of the longest repetition.
Constraints

1 \le n \le 10^6

Example
Input:
ATTCGGGA

Output:
3
"""

from functools import partial
from itertools import takewhile
import operator as op
from typing import Generator


def lengthes(dna: str) -> Generator[int, None, None]:
    if not dna:
        return

    length = len(list(takewhile(partial(op.eq, dna[0]), dna)))

    yield length
    yield from lengthes(dna[length:])


def main(dna: str) -> int:
    return max(lengthes(dna))


if __name__ == "__main__":
    print(main(input("DNA ? ")))
