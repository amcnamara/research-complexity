"""Exact thinning and biased binary channel controls."""
from fractions import Fraction as F
from itertools import product


def check(n, q):
    words = list(product((0, 1), repeat=n))
    t = 2*(1-q)
    for a in words:
        total = sum(t**sum(b)*(1-t)**(n-sum(b))/2**sum(b) for b in words
                    if all(i <= j for i, j in zip(a, b)))
        assert total == (1-q)**sum(a)*q**(n-sum(a))
    for z in words:
        total = 0
        for u in words:
            matched = sum(x == y for x, y in zip(u, z))
            total += q**matched * (1-q)**(n-matched)
        assert total == 1
    return len(words)


if __name__ == "__main__":
    print("Masks and target words each:", sum(
        check(n, F(i, 16)) for n in range(1, 7) for i in range(8, 17)))
    parts = [(i, j) for i, j in product(range(1, 8), repeat=2) if not i & j]
    assert all(i.bit_count()*j.bit_count() <= 2 for i, j in parts)
    print("Disjoint pairs:", len(parts))
