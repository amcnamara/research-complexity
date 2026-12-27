"""Exact checks of the paired-input extension. No rank minimization."""
from itertools import product
from fractions import Fraction


def code(x):
    return tuple(b for a in x for b in (a, 1-a))


def pair(u, i):
    return u[2*i:2*i+2]


def first(u, a):
    return next((i for i in range(len(u)//2) if pair(u, i) == (a, a)), None)


def extend(u, f):
    if first(u, 1) is not None:
        return 1
    if first(u, 0) is not None:
        return 0
    return f[u[::2]]


def factors(u, v, e):
    # An invalid yes row owns the whole row, including invalid no columns.
    # On remaining rows, invalid no columns choose the second block.
    r, c = first(u, 1), first(v, 0)
    n = len(u)//2
    for i in range(n):
        for j in (2*i, 2*i+1):
            yield (r is not None and i != r)*u[j], 1-v[j]
            yield (r is None)*u[j], (c is not None and i != c)*(1-v[j])
        yield int(r == i), 2-sum(pair(v, i))-e
        yield (r is None)*(sum(pair(u, i))-e), int(c == i)


def check():
    n = 2
    inputs = list(product(range(2), repeat=n))
    words = list(product(range(2), repeat=2*n))
    count = 0
    for table in product(range(2), repeat=len(inputs)):
        f = dict(zip(inputs, table))
        assert all(extend(code(x), f) == f[x] for x in inputs)
        for u, v in product(words, repeat=2):
            if not extend(u, f) or extend(v, f):
                continue
            h = sum(a*(1-b) for a, b in zip(u, v))
            d = sum(a != b for a, b in zip(u, v))
            assert h >= 1
            core = first(u, 1) is None and first(v, 0) is None
            for e in (Fraction(1), Fraction(1, 3), Fraction(1, 2**20)):
                terms = list(factors(u, v, e))
                assert len(terms) == 6*n and all(a >= 0 and b >= 0 for a, b in terms)
                extra = sum(a*b for a,b in terms)
                base = sum(a != b for a,b in zip(u[::2], v[::2]))
                assert extra + core*(base-e) == h-e
                reverse = sum((1-a)*b for a,b in zip(u,v))
                assert extra + (not core)*reverse + core*2*(base-e/2) == d-e
                count += 1
    # Any two labels are compatible across the two incomparable sets.
    mixed = [(1, 1, 0, 0) + code(x) for x in inputs]
    union = mixed + [code(x) for x in product(range(2), repeat=n+2)]
    assert all(u == v or any(a > b for a, b in zip(u, v))
               for u,v in product(union, repeat=2))
    print(count, "shifted pairs checked in both metrics;", len(union), "antichain points")


if __name__ == "__main__":
    check()
