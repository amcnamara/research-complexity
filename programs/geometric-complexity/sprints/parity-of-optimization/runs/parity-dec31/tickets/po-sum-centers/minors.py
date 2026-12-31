"""Shared reference minors, bounded integer readings, explicit missed patches."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial
from moves import det
from replay import COORD, E, K, SIGNS, TABLE, dot, price, tests


def pool_test():
    n = 4
    pool = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    # Includes doubling, multiple reconvergences, and later reuse of a double.
    program = [(0, 0), (4, 1), (4, 2), (5, 6), (7, 7), (8, 2), (9, 5), (8, 10)]
    count = 0
    for a, (i, j) in enumerate(program, 1):
        pool.append(tuple(x+y for x, y in zip(pool[i], pool[j])))
        for m in range(1, n+1):
            for cols in combinations(range(n), m):
                for selected in combinations(pool, m):
                    assert abs(det([tuple(z[c] for c in cols) for z in selected])) <= 2**a
                    count += 1
    for size in range(1, 20):
        for q in range(size+1):
            assert 2**q*factorial(size-q) <= max(2**size, factorial(size))
    print("physical reference minors:", count)


def saturation():
    star = next(tests())[1]
    pair = COORD.index((1, 2))
    for B in (0, 2, 6, 40, 200):
        limit = 2**B
        multiple = 4*limit
        cap = min(64, limit)
        for u, t in product(range(-cap, cap+1), repeat=2):
            if B <= 6:
                assert abs(multiple*u-t) >= abs(t)
        for s in SIGNS:
            center, _ = price(s, star)
            v = list(center)
            t = v[E]
            # A small signed penalty on a nontree pair of the first block.
            c = F(9*t, 8*multiple)
            assert abs(c/2) < 1
            v[pair] += c
            v[COORD.index((1,))] -= c/2
            v[COORD.index((2,))] -= c/2
            if s[1] != s[2]:
                v[0] -= c/2
            assert all(dot(r, v) == 0 for r in TABLE[s])
            h = K*abs(t)
            d = abs(multiple*v[pair]-t)
            assert 0 < 4*d < abs(t)
            assert max(map(abs, v)) < h
            shift = 2*h+16*K*(2*d-abs(t))
            assert shift < -h
    print("all readings through B=6 on sampled budgets, all 8 signs at 5 budgets through B=200")


if __name__ == "__main__":
    pool_test()
    saturation()
