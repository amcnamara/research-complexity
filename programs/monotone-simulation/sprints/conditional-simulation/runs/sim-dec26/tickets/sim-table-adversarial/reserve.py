"""Finite tests of the guarded projection and the two kinds of spare zeros."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, isqrt

checks = Counter()


def parameters(v, p):
    r = comb(v, 2)
    big = v**p
    n = comb(big, 2)
    d = big//2//(2*(r+1)*(big-1).bit_length())
    g = isqrt((n-1).bit_length()-1)+1
    assert 2**((g-1)**2) < n <= 2**(g*g)
    return r, 2*d, g


# Choose gamma=1. These are inside the previously claimed exponent range.
for p in (3, 4, 5, 6):
    for exponent in range(12, 41):
        r, D, g = parameters(2**exponent, p)
        assert D >= g
        assert (D < r+g) == (p <= 4)
        checks["reserve_too_small" if p <= 4 else "large"] += 1

for d in range(1, 5):
    for bit in (0, 1):
        marks = defaultdict(Counter)
        for u in range(2*d):
            for fixed in combinations([i for i in range(2*d) if i != u], d):
                y = frozenset(fixed) | ({u} if bit else set())
                marks[y][u] += 1
        assert len(marks) == comb(2*d, d+bit)
        for y, c in marks.items():
            assert set(c) == {u for u in range(2*d) if (u in y) == bit}
            assert sum(c.values()) == d+bit
            checks["uniform"] += 1
    for r in range(1, 15):
        for a, g in product(range(r+1), range(1, 2*d+1)):
            for t in range(min(r, a+g)+1):
                if t < a:
                    checks["guarded"] += 1
                    continue
                need = a+g-t
                assert 0 <= need <= g
                assert (r-a)+(r*d+t)+need == r*d+r+g
                checks["projected"] += 1
            for b in range(2*d-g+1):
                for removed in range(a+1):
                    assert g+removed <= 2*d+a-b
                    checks["trimmed"] += 1
            # Every passing upper count vector induces a word of weight <= a+g.
            if r <= 4:
                for excess in product(range(d+1), repeat=r):
                    if sum(excess) <= a+g:
                        assert sum(x > 0 for x in excess) <= a+g
                        checks["uneven"] += 1
print(dict(checks))
