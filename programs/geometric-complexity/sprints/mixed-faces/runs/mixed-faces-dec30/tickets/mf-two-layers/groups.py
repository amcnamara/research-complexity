"""Check cyclic interval counts and exact flag blockers."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from tiles import recode


def check():
    intervals = blocked = 0
    for n in range(4, 65):
        s = isqrt(n)
        for num in (n, (n+1)//2):
            for size in range(1, min(num+1, 2*s)):
                hits = sum(any((i+k) % num < size for k in range(s)) for i in range(num))
                assert hits == min(num, s+size-1) and hits <= 3*s
                intervals += 1
        if n > 16:
            continue
        for a in range(n):
            alpha = (1+F(2*a+1, 2*n))/2
            row = recode([alpha if k == a else 0 for k in range(n)])
            assert row[a] == F(1, 2)
            for k, level in product(range(n), range(9)):
                u = recode([F(level, 8) if i == k else 0 for i in range(n)])
                assert a == k or u[a] == 0
                assert max(row[a], min(u[a], 1-u[a])) == F(1, 2)
                blocked += 1
    print("cyclic counts", intervals, "blocked axes", blocked)


if __name__ == "__main__":
    check()
