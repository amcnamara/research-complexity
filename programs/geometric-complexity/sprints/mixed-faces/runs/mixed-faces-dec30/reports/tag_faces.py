"""Exact checks for the tag restriction of a mixed-face sum. No third-party packages."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd
from random import Random

rng = Random(213651)


def rank(rows):
    pivots = {}
    for line in rows:
        v = tuple(map(Fraction, line))
        for i, b in pivots.items():
            if v[i]:
                v = tuple(x - v[i] * y for x, y in zip(v, b))
        if any(v):
            i = next(j for j, x in enumerate(v) if x)
            pivots[i] = tuple(x / v[i] for x in v)
    return len(pivots)


def difference(a, b):
    return tuple(x - y for x, y in zip(a, b))


def tags():
    # Free coordinates and label-specific tag assignments. Check all vertex
    # slacks, as well as the rank of the tied selector-bank readings.
    checks = 0
    for p in range(2, 8):
        k = (p - 1).bit_length()
        C = [tuple((j >> t) & 1 for j in range(p)) for t in range(k)]
        for c in C:
            for j, x, y in product(range(p), range(2), range(2)):
                h = x*y - c[j]*(x+y-1)
                assert h == int(x == y == 1-c[j])
                if y == c[j]:
                    assert h == 0 and x*y == c[j]*x
                checks += 1
        # One common generic price on the tags breaks all permutation ties.
        coeff = [sum(2**i*c[j] for i, c in enumerate(C)) for j in range(p)]
        scores = [sum(a*b for a, b in zip(coeff, z)) for z in permutations(range(p))]
        assert scores.count(max(scores)) == 1
        for i, j in combinations(range(p), 2):
            assert any(c[i] != c[j] for c in C)
            checks += 1
        # The same binary codes may leave dense, non-edge contrasts invisible.
        if p == 4:
            v = (1, -1, -1, 1)
            assert sum(v) == 0 and all(sum(x*y for x, y in zip(v, c)) == 0 for c in C)
    return checks


def clean_cells():
    # Direction vectors are parametrized by arbitrary real coefficients.
    # Each matrix entry below is a linear form on that parameter space.
    cases = 0
    for m, q in [(5, 2), (6, 3), (7, 3)]:
        for d in range(1, m*m, 2):
            for style in range(3):
                if style == 0:
                    forms = [tuple(int(j == i) for j in range(d)) for i in range(m*m)]
                elif style == 1:
                    forms = [tuple(int(j == i % d) for j in range(d)) for i in range(m*m)]
                else:
                    forms = [tuple(rng.randrange(-1, 2) for _ in range(d)) for _ in range(m*m)]
                rng.shuffle(forms)
                active = {(a, b): forms[a*m+b] for a in range(m) for b in range(m)}
                dim = rank(active.values())
                rows, cols = set(range(m)), set(range(m))
                forced = []
                # Multiplying a vector by an integer in elimination does not
                # change whether a remaining form vanishes on the kernel.
                def pin(v):
                    if any(v):
                        i = next(k for k, x in enumerate(v) if x)
                        forced.append(i)
                        for z, u in active.items():
                            if u[i]:
                                w = tuple(v[i]*x-u[i]*y for x, y in zip(u, v))
                                divisor = gcd(*w) or 1
                                active[z] = tuple(x//divisor for x in w)

                while len(rows) > q:
                    a = max(rows, key=lambda i: rank(active[i, j] for j in cols))
                    for b in cols:
                        pin(active[a, b])
                    rows.remove(a)
                while len(cols) > q:
                    b = max(cols, key=lambda j: sum(any(active[i, j]) for i in rows))
                    for a in rows:
                        pin(active[a, b])
                    cols.remove(b)
                live = sum(any(active[i, j]) for i in rows for j in cols)
                assert live*(m-q)**2 <= dim*q*q
                assert len(set(forced)) == len(forced)
                cases += 1
    return cases


def coupled():
    # Triangular witnesses, with a completely independent linear map
    # from the same parameters into the observed mixed cells.
    count = 0
    for r in range(1, 6):
        for n in range(1, 10):
            for _ in range(8):
                # x[a][j][i] is the j-th coordinate of column a on witness i.
                x = [[[rng.randrange(-1, 2) if i <= a else 0 for i in range(n)]
                      for j in range(r)] for a in range(n)]
                for a in range(n):
                    x[a][rng.randrange(r)][a] = 1
                z = [[rng.randrange(-1, 2) for _ in range(n)] for _ in range(n)]
                c = max(product(range(2), repeat=r),
                        key=lambda s: sum(sum(s[j]*x[a][j][a] for j in range(r)) != 0
                                          for a in range(n)))
                y = [[sum(c[j]*x[a][j][i] for j in range(r)) for i in range(n)]
                     for a in range(n)]
                assert 2*rank(y) >= n
                assert 4*max(rank(z), rank(difference(v, w) for v, w in zip(z, y))) >= n
                count += 1
    return count


if __name__ == "__main__":
    print("tag and contrast checks", tags())
    print("restricted matrix spaces", clean_cells())
    print("coupled rank comparisons", coupled())
