"""Recompute the pinned eight coordinates independently, including both facing signs."""

from fractions import Fraction
from itertools import product
from math import comb, prod


def falling(h, d):
    return prod(h-j for j in range(d))


def count_panel(n):
    delta = Fraction(1, 2**n)
    c = [n+1]+[n+Fraction(1, 2**i) for i in range(1, n+1)]
    atoms = [
        [(n, 0)],                                # X at the first terminal left
        [(n, 0, j) for j in range(1, n)],         # left suffix
        [(n, i, 0) for i in range(1, 2*n)],       # facing right suffix
        [(n, 2)],
        [(n, i, 1) for i in range(1, 2*n)],
        [(1, 0, j) for j in range(2*n, 4*n)],
        [(0, 2*n, 0)],
        [(0, 2*n, 2*n)],
    ]

    def weight(items):
        acts = set()
        edges = {it for it in items if len(it) == 3}
        acts.update(it for it in items if len(it) == 2)
        for l, i, j in edges:
            if l and i < 2*n:
                acts.add((l, i))
            if l < n:
                acts.add((l+1, j % (2*n)))
        p = Fraction(1)
        for link in {l for l, _, _ in edges}:
            used = [(i, j) for l, i, j in edges if l == link]
            s = len(used)
            if any(len({e[r] for e in used}) < s for r in (0, 1)):
                return Fraction(0)
            p /= falling(c[link] if link == n else c[link]+n, s)
        for layer in {l for l, _ in acts}:
            s = sum(l == layer for l, _ in acts)
            p *= falling(c[layer], s)/falling(2*n, s)
        return p

    # Compute positive moments, then solve for Walsh moments and all mask prices.
    m = {}
    for subset in range(256):
        if subset.bit_count() <= n:
            factors = [atoms[i] for i in range(8) if subset >> i & 1]
            m[subset] = sum(weight(cell) for cell in product(*factors))
    signs = {u: sum((-2)**s.bit_count()*p for s, p in m.items() if s & u == s) for u in m}
    assert max(map(abs, signs.values())) <= 2
    peak = [Fraction(0), Fraction(0)]
    bare = []
    for pattern in product((-1, 0, 1), repeat=8):
        pos = sum(1 << i for i, x in enumerate(pattern) if x == 1)
        fixed = sum(1 << i for i, x in enumerate(pattern) if x != -1)
        w = fixed.bit_count()
        value = sum((-1)**((u & pos).bit_count())*p for u, p in signs.items()
                    if u & fixed == u)/4**w
        if pattern[:2] == (1, 0) and pattern[2] != -1:
            b = pattern[2]
            peak[b] = max(peak[b], abs(value))
            if w == 3:
                bare.append(value)
    assert peak[0] == {2: Fraction(9, 512), 3: Fraction(1, 48), 4: Fraction(1, 64)}[n]
    if n >= 3:
        assert bare == [Fraction(1, 16*n), delta/(16*n)]
    print("n, common descent peak, left-only peak, bare pair", n, *peak, *bare)


def optional_variation():
    for n in range(1, 161):
        for k in range(n//4+1):
            mass = sum(Fraction(comb(k, d)*(n+1), (n+1-k+d)*comb(n-k+d, d))
                       for d in range(k+1))
            assert 1 <= mass <= Fraction(n+1, n+1-2*k) <= 2
    print("optional retention variation through n=160")


if __name__ == "__main__":
    for size in (2, 3, 4):
        count_panel(size)
    optional_variation()
