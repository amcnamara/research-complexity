"""Exact checks on the specified moment losses and dyadic optimizer cells."""
from fractions import Fraction as F
from itertools import combinations, product


def mask_losses():
    count = 0
    for r in (1, 2, 3):
        for a in combinations(range(3*r), r):
            for bits in product((0, 1), repeat=3*r+2):
                s, t, *v = bits
                j = sum(v[i] for i in a)
                price = (-t + s*t + sum(t*v[i] - s*v[i] for i in a)
                         - sum(v[i]*v[l] for i, l in combinations(a, 2)))
                d = s + 1 - t + j
                assert -price == (d-1)*(d-2)//2 >= 0
                assert any(bits) or price == 0
                count += 1
    return count


def row(p, x):
    c = []
    for step in range(p, 0, -1):
        a = 2*x - (2**step-1)
        c.extend((max(a, 0), max(-a, 0)))
        x -= max(a, 0)
    return tuple(c)


def column(p, j):
    f = []
    for step in range(p, 0, -1):
        last = 2**step-1
        y = min(j, last-j)
        f.extend((last-y-j, j-y))
        j = y
    return tuple(f)


def combine(a, b, t):
    return tuple((1-t)*x+t*y for x, y in zip(a, b, strict=True))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def check():
    cells = ties = losing_at_tie = entries = triple_tests = 0
    for p in range(1, 8):
        last = 2**p-1
        columns = [column(p, j) for j in range(last+1)]
        assert all(len(c) == 2*p and min(c) >= 0 for c in columns)
        for i in range(last+1):
            cells += 1
            left = max(F(0), i-F(1, 2))
            right = min(F(last), i+F(1, 2))
            for x in {left, right, (2*left+right)/3}:
                c = row(p, x)
                assert min(c) >= 0
                assert c == combine(row(p, left), row(p, right), (x-left)/(right-left))
                for j, f in enumerate(columns):
                    gap = (x-j)**2-(x-i)**2
                    assert dot(c, f) == gap >= 0
                    assert (gap == 0) == (abs(x-j) <= F(1, 2))
                    entries += 1
                    if x == right and i < last:
                        losing_at_tie += gap > 0
            ties += i < last
        if p <= 5:
            for i, j, k in combinations(range(last), 3):
                assert ((j-i)*(k*(k+1)-i*(i+1)) -
                        (k-i)*(j*(j+1)-i*(i+1))) == (j-i)*(k-i)*(k-j) > 0
                triple_tests += 1
    print("direct prices", mask_losses())
    print("cells, ties, losing entries at ties, all gap checks, triples",
          cells, ties, losing_at_tie, entries, triple_tests)


if __name__ == "__main__":
    check()
