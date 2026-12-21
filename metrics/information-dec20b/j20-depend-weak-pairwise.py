"""Finite checks for the random-phase triple law."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def sign(x):
    return (-1)**x.bit_count()


def faces():
    even = [x for x in range(512) if sign(x) == 1]
    face = [x for x in even if x.bit_count() == 4]
    counts = Counter(x ^ z for x in face for z in even)
    assert counts == {x: 126 for x in even}
    return sum(counts.values())


def law(word, start, rho):
    n = len(word)
    return sum(prod(1+rho*prod(word[i:i+3])
                    for i in range((u-start) % 3, n-2, 3))
               for u in range(3)) / (3*2**n)


def test(rho):
    p = [Q(1+rho*sign(x), 512) for x in range(512)]
    for a, b, c in product(range(8), repeat=3):
        x = a + 8*b + 64*c
        assert p[x] == (1-rho)/512 + (rho/256 if sign(x) > 0 else 0)
        assert p[x]*64 == (1+rho*sign(c ^ (sign(a)*sign(b) < 0)))/8
    for i, j in combinations(range(3), 2):
        marg = Counter()
        for x, w in enumerate(p):
            marg[(x >> (3*i)) & 7, (x >> (3*j)) & 7] += w
        assert len(marg) == 64 and set(marg.values()) == {Q(1, 64)}

    n = 9
    values = {x: law(x, 0, rho) for x in product([-1, 1], repeat=n)}
    assert sum(values.values()) == 1
    assert all(w == law(x, -1, rho) for x, w in values.items())
    for i, j in combinations(range(n), 2):
        pairs = Counter()
        for x, w in values.items():
            pairs[x[i], x[j]] += w
        assert len(pairs) == 4 and set(pairs.values()) == {Q(1, 4)}
    mean = sum(w*prod(x[:3]) for x, w in values.items())
    both = sum(w*prod(x[:3])*prod(x[6:]) for x, w in values.items())
    assert mean == rho/3 and both-mean**2 == 2*rho*rho/9
    return len(values)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    print("face terms", faces())
    checked = [test(r) for r in (Q(1, 100), Q(1, 4), Q(3, 4), Q(95, 96))]
    print("block words and sign windows", 512*len(checked), sum(checked))
