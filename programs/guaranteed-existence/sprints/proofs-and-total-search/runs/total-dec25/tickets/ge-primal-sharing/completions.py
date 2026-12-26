"""Signed fan completions on the prefix and fair core tests."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

TRI = frozenset({(0, 1), (1, 2), (2, 0)})


def columns(m):
    """Positive sink and negative source. Include all literals."""
    outside = set(range(3, m))
    for k in range(m//4+1):
        value = Fraction(comb(k+2, 2), comb(m-3, k))
        for leaves in combinations(outside, k):
            base = TRI | {(0, v) for v in leaves}
            rest = outside-set(leaves)
            for y in rest:
                star = frozenset((y, v) for v in (rest-{y}) | {0})
                yield base | {(v, u) for u, v in star}, value, y
                yield base | star, -value, y


def structural(m):
    merged = Counter()
    for edges, value, y in columns(m):
        assert len(edges) == len({frozenset(e) for e in edges}) == m
        assert {x for edge in edges for x in edge} == set(range(m))
        assert all(a in (0, 1, y) or b in (0, 1, y) for a, b in edges)
        assert TRI <= edges
        # A connected unicyclic graph with that triangle.
        assert (0, y) in edges or (y, 0) in edges
        assert all(a in (0, y) or b in (0, y) for a, b in edges-TRI)
        merged[edges] += value
    raw = 2*sum(comb(k+2, 2)*(m-3-k) for k in range(m//4+1))
    mass = sum(abs(c) for c in merged.values())
    assert mass <= raw <= 2*m*comb(m, 3)
    return merged, mass


def predicted(m, s):
    """Condition on a specified oriented triangle in the core."""
    n, l = m-3, s-3
    full = truncated = debit = Fraction()
    for k in range(n+1):
        pos = sum(Fraction(comb(l, x)*comb(n-l, k-x), comb(n, k)*2**x)
                  for x in range(min(k, l)+1))
        full += comb(k+2, 2)*pos
        if k <= m//4:
            truncated += comb(k+2, 2)*pos
            debit += comb(k+2, 2)*Fraction(l*(n-k), n*2**l)
    p = Fraction(comb(s, 3), 8*comb(m, 3))
    assert p*full == 1-Fraction(1+s+comb(s, 2), 2**s)
    return truncated-debit


def direct(m, j, s, table):
    """Fix labels using symmetry outside the specified triangle."""
    core = range(s)
    first = range(s, s+j)
    last = range(s+j, m)
    fixed = set(TRI) | set(combinations(first, 2)) | set(combinations(last, 2))
    fixed |= {(v, u) for v in first for u in core}
    fixed |= {(v, u) for v in [*first, *core] for u in last}
    free = [(a, b) for a, b in combinations(core, 2) if b >= 3]
    total = Fraction()
    for bits in range(1 << len(free)):
        tournament = fixed | {(a, b) if (bits >> i) & 1 else (b, a)
                              for i, (a, b) in enumerate(free)}
        score = sum((c for e, c in table.items() if e <= tournament), Fraction())
        if j:
            assert score == 0
        total += score
    return total / 2**len(free)


def vandermonde():
    for n in range(41):
        for b in range(n+1):
            assert sum(comb(k+2, 2)*comb(n-k, b) for k in range(n+1)) == comb(n+3, b+3)
    print("convolution passed through 40 outside labels")


if __name__ == "__main__":
    vandermonde()
    for m in range(7, 11):
        table, mass = structural(m)
        print(m, "terms", len(table), "mass", mass)
        for s in range(3, min(6, m-m//4-1)+1):
            for j in range(m-m//4-s):
                actual = direct(m, j, s, table)
                assert actual == (0 if j else predicted(m, s))
                if not j:
                    p = Fraction(comb(s, 3), 8*comb(m, 3))
                    deficit = 1-Fraction(s, 2**(s-1))-p*actual
                    assert deficit > 0
                    print(" core", s, "deficit", deficit)
    for m in (20, 100, 200):
        s = m//2
        p = Fraction(comb(s, 3), 8*comb(m, 3))
        print(m, "large core deficit", float(1-Fraction(s, 2**(s-1))-p*predicted(m, s)))
