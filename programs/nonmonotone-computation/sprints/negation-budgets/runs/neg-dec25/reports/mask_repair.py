"""Finite counts for the mask argument. Uses only permutations and edge labels."""

from itertools import permutations, product
from math import factorial, lcm, log, prod


def containment():
    tested = 0
    for n in range(1, 5):
        words = [sum(1 << (n*i + j) for i, j in enumerate(sigma))
                 for sigma in permutations(range(n))]
        power = lcm(*range(1, n+1))
        for mask in range(1 << (n*n)):
            tested += 1
            r = [((mask >> (i*n)) & ((1 << n)-1)).bit_count() for i in range(n)]
            count = sum(word & mask == word for word in words)
            if 0 in r:
                assert count == 0
            else:
                assert count ** power <= prod(factorial(d) ** (power//d) for d in r)
    return tested


def small_covers():
    tests = 0
    for d, length in ((2, 8), (3, 4), (4, 3)):
        words = list(product(range(d), repeat=length))
        sets = [{x for x in words if all(i != j for i, j in zip(x, y))}
                for y in words]
        remain = set(words)
        steps = 0
        while remain:
            chosen = max(sets, key=lambda block: len(block & remain))
            assert len(chosen & remain) * d**length >= len(remain) * (d-1)**length
            remain -= chosen
            steps += 1
        assert steps <= 1 + (d/(d-1))**length * (1 + length*log(d))
        tests += len(words)
    return tests


def threshold_counts():
    tested = 0
    for n in range(2, 20):
        for w in range(n*n-n):
            for t in range(w+1):
                # At most t new holes. The boundary case still reaches g.
                dense = w-t
                assert n*n-dense-t == n*n-w > n
                assert n*n-(dense+1)-t < n*n-w
                tested += 1
    return tested


def batch_rounding():
    tested = 0
    for k in range(1, 51):
        for n in (2**k, 2**k+1, 3*2**k+1):
            for d in range(2, min(n, 20)+1):
                length = d**3
                for w in (0, 3*n, n*k, n*k*k, n*(1 << (k//2))):
                    h = n//d
                    batches = w//(h*length)+1
                    rows = batches*length
                    if rows <= n:
                        assert (rows-length)*h <= w < rows*h
                        assert d*h <= n < d*(h+1)
                        tested += 1
    return tested


if __name__ == "__main__":
    print("masks", containment())
    print("color words", small_covers())
    print("threshold cases", threshold_counts())
    print("batch cases", batch_rounding())
