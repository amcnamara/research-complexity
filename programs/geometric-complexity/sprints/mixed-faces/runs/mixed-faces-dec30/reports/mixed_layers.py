"""Finite checks for the layer reduction. Standard library, exact arithmetic."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

def words(q):
    return product((0, 1), repeat=q)


def supports():
    # q = 8, group size 2. Both free coordinates can change at one label.
    counts = {pat: Counter() for pat in words(2) if any(pat)}
    n = 0
    for a in combinations(range(8), 2):
        for b in combinations(sorted(set(range(8)) - set(a)), 2):
            n += 1
            for pat, bins in counts.items():
                union = tuple(sorted(i for group, use in zip((a, b), pat)
                                     if use for i in group))
                bins[union] += 1
    assert n == 420
    for pat, bins in counts.items():
        assert len(bins) == comb(8, 2*sum(pat))
        assert len(set(bins.values())) == 1
        assert max(bins.values()) * comb(8, 2) <= n
    for weight in (-2, 1):
        assert len({tuple(weight*b for b in d) for d in words(6)}) == 64
    print(n, "ordered group choices, support counts", [len(b) for b in counts.values()])


def face():
    # q = 4, group size 1. Groups {1} and {3}, free columns 0 and 1.
    seen, checked = Counter(), 0
    for j, x, y in product(range(2), words(4), words(4)):
        checked += 1
        s = [int(i == j) for i in range(2)]
        slack = 0
        for i, w in enumerate(s):
            slack += w*(x[0]+x[2]+abs(y[2]-i)+abs(y[3]-(1-i)))
        for a, b in ((1, 0), (3, 1)):
            v = x[a]*y[b]
            masks = [v-sum(s[i]*(x[a]+y[b]-1) for i, bit in enumerate(u) if bit)
                     for u in words(2)]
            assert min(masks) >= 0
            slack += sum(masks[:3])
        survives = (x[0] == x[2] == 0 and y[2:] == (j, 1-j)
                    and x[1]+y[0] == x[3]+y[1] == 1)
        assert survives == (slack == 0)
        if survives:
            seen[j, x[1], y[1], x[1]*y[1]] += 1
    assert seen == Counter((j, x, y, x*y) for j, x, y in words(3))
    print(checked, "atoms,", sum(seen.values()), "survivors")


def layers():
    # n1 prices a discarded zero row. Vary it while other prices are fixed.
    # An unequal-slope pair would tie at 0. The equal slopes tie at z = 0.
    def value(n0, n1, z):
        shared = max(n0+abs(z), n0-2*z, n1+z)
        return max(2*shared-n0, -shared+3*z, n1) + shared
    t = Fraction(1, 128)
    checked = 0
    for u, v in product(range(-4, 5), repeat=2):
        a = u + max(abs(v), -2*v)
        predicted = max(2*a-u, -a+3*v) + a
        for base in (-1, -2):
            assert (value(t*u, base, t*v)-value(0, base, 0))/t == predicted
            checked += 1
    print(checked, "signed shared derivatives")


if __name__ == "__main__":
    supports()
    face()
    layers()
