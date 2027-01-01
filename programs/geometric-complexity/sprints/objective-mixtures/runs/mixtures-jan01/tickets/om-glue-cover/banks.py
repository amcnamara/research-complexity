"""Exact balance and within-bank tight restrictions for repeated literals."""
from fractions import Fraction
from itertools import combinations
from math import comb


def balance():
    cases = 0
    for r in range(1, 9):
        for n in range(8*r, 24*r, 2):
            h = n//2
            for j in range(2*r+1):
                for k in range(j+1):
                    p = Fraction(comb(n-j, h-k), comb(n, h))
                    assert p >= Fraction(1, 4**j)
                    if j < 2*r:
                        assert min(h-k, h-(j-k))*4 >= n-j
                    cases += 1
    return cases


def row_rank(rows):
    pivot = {}
    for r in rows:
        a = [Fraction(x) for x in r]
        for k, x in enumerate(a):
            if not x:
                continue
            if k not in pivot:
                pivot[k] = [v/x for v in a]
                break
            a = [v-x*w for v, w in zip(a, pivot[k])]
    return len(pivot)


def within(b):
    # Four labels of each sign of each bit within a bank. Test every
    # additive direction against all tight triples of that bank.
    labels = list(range(8*b))
    triples = [u for u in combinations(labels, 3)
               if any(i//8 == j//8 and i//4 != j//4 for i, j in combinations(u, 2))]
    rows = [[int(i in u) for i in labels] for u in triples]
    assert row_rank(rows) == len(labels)
    return len(rows)


if __name__ == "__main__":
    print("conditional assignments", balance())
    print("within-bank equations", {b: within(b) for b in range(3, 6)})
