"""Rational checks of the positive Gram construction and synthetic escape."""
from fractions import Fraction as F
from itertools import combinations, product

pairs = list(combinations(range(4), 2))
p = len(pairs)
eps = F(1, 4)
words = range(8)


def rank(rows):
    pivots = {}
    for values in rows:
        v = list(map(F, values))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = [x / v[i] for x in v]
                break
            v = [x - v[i] * y for x, y in zip(v, pivots[i])]
    return len(pivots)


def record(b):
    """The first 1+p coordinates are the reference and powers.
    Subsequent entries store squares of the unary product defect terms.
    """
    t = F(1, 2**b)
    powers = [t**j for j in range(p + 1)]
    remainder = []
    for j in range(1, p + 1):
        q = F(1)
        for k in (1, 2, 4):
            a = F(1, 2 ** (j * (b & k)))
            remainder.append(q*q*(1 - a*a))
            q *= a
        assert q == powers[j]
    assert sum(x*x for x in powers) + sum(remainder) == p + 1
    assert all(x >= 0 for x in remainder)
    return powers


def gram():
    # h(a) is a standard unit vector in dimension 4.
    # The defect blocks carry the identity, so omit them.
    n = 4*(1+p)
    M = [[F(i == j) for j in range(n)] for i in range(n)]
    for k, (i, j) in enumerate(pairs, 1):
        for u, v in [(i, 4*k+j), (j, 4*k+i)]:
            M[u][v] = M[v][u] = eps/4
    assert all(r[i] > sum(map(abs, r)) - r[i] for i, r in enumerate(M))
    return M


def distortion(M, t, h):
    # Compare Gram energy with the identity on the active coordinates.
    u = [x*y for x in t for y in h]
    return sum(v*(sum(x*y for x, y in zip(row, u)) - v)
               for row, v in zip(M, u))


def check():
    M = gram()
    tab = [record(b) for b in words]
    tests = [[F(i == j) for j in range(4)] for i in range(4)]
    tests += [list(map(F, x)) for x in product((-1, 0, 1), repeat=4)]
    tests += [[F(-1, 3), F(3, 2), F(-9), F(0)]]
    for b in words:
        for h in tests:
            assert distortion(M, tab[b], h) == (
                eps * sum(tab[b][k]*h[i]*h[j]
                          for k, (i, j) in enumerate(pairs, 1))
            )
    for size in (p, p+1, p+2):
        for sub in combinations(words, size):
            assert rank([tab[b] for b in sub]) == min(size, p+1)
    # Subtract the reference word. Independent contractions with reference zero
    # remove every coupling, even on superpositions of the payload rows.
    kernel = [[x-y for x, y in zip(tab[b], tab[0])] for b in range(1, p+1)]
    assert rank(kernel) == p
    assert all(not u[0] for u in kernel)
    assert distortion(M, tab[0], [1, 1, 0, 0]) != 0
    means = [sum(col)/len(tab) for col in zip(*tab)]
    centered = [[F(1)] + [(x-y)/2 for x, y in zip(row[1:], means[1:])]
                for row in tab]
    assert rank(centered) == p+1
    for row in tab:
        for s, mu in zip(row[1:], means[1:]):
            assert ((s-mu)/2)**2 + ((s+mu)/2)**2 + (2-s*s-mu*mu)/2 == 1
    for h in tests:
        assert sum(distortion(M, row, h) for row in centered) == 0
        for u in kernel:
            assert distortion(M, u, h) == 0
    assert distortion(M, centered[0], [1, 1, 0, 0]) != 0
    print(f"{len(tab)*len(tests)} energies, rank checks on 37 subsets, "
          f"{len(kernel)*len(tests)} kernel controls, {len(tests)} centered sums, "
          f"synthetic dimension {p}")


if __name__ == "__main__":
    check()
