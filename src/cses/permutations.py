r"""
A permutation of integers 1,2,\ldots,n is called beautiful if there are no adjacent elements whose difference is 1.
Given n, construct a beautiful permutation if such a permutation exists.
Input
The only input line contains an integer n.
Output
Print a beautiful permutation of integers 1,2,\ldots,n. If there are several solutions, you may print any of them. If there are no solutions, print "NO SOLUTION".
Constraints

1 \le n \le 10^6

Example 1
Input:
5

Output:
4 2 5 3 1
Example 2
Input:
3

Output:
NO SOLUTION
"""

from itertools import permutations, pairwise, filterfalse, starmap
import operator as op


def main(n: int) -> list[int] | None:
    return next(
        map(
            list,
            filterfalse(
                lambda p: 1 in tuple(map(abs, starmap(op.sub, pairwise(p)))),
                permutations(range(1, n + 1), n),
            ),
        ),
        None,
    )


if __name__ == "__main__":
    print(main(int(input("? "))) or "NO SOLUTION")
