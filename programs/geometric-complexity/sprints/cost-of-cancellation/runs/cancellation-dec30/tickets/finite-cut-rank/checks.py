"""Reproduce fixed star-matching controls and finite sublevel checks."""

from fractions import Fraction
from itertools import product
from math import floor
from random import Random


def chart(A, C, X, P):
    """Expand (2) at the central price using singles on the diagonal."""
    t, q, m = len(A), len(C), len(X)
    n = t + q + 2*m + 1
    w = [[0]*n for _ in range(n)]
    for i in range(t+q, n):
        w[i][i] = -P
    for rows, offset, start in ((A, 0, t+q), (C, t, t+q+m)):
        for i, word in enumerate(rows):
            index = offset+i
            w[index][index] = P * (int(offset == 0) - sum(word))
            for h in range(i):
                dot = sum(x*y for x, y in zip(rows[h], word))
                w[h+offset][index] = -2*P*(1+dot)
            for l in range(m):
                w[index][start+l] = 2*P*word[l]
    for a, b in product(range(m), repeat=2):
        w[t+q+a][t+q+m+b] = X[a][b]
    for i in range(t):
        for j in range(q):
            w[i][t+j] = -sum(
                A[i][a]*X[a][b]*C[j][b] for a, b in product(range(m), repeat=2)
            )
    return w


def star_values(A, C, w):
    """Direct weights of the explicitly supplied star edges."""
    t, q, n = len(A), len(C), len(w)
    values = []
    for i, j in product(range(t), range(-1, q)):
        flags = tuple(int(j == h) for h in range(q))
        word = (tuple(int(i == h) for h in range(t)) + flags + A[i]
                + (C[j] if j >= 0 else (0,)*len(C[0])) + (0,))
        values.append(sum(word[a]*word[b]*w[a][b] for a in range(n) for b in range(a, n)))
    return values


class Formal:
    """Only coefficients of independent formal hinge outputs are tracked."""

    def __init__(self, terms):
        self.terms = terms

    def __add__(self, other):
        if not isinstance(other, Formal):
            return self
        c = self.terms.copy()
        for key, val in other.terms.items():
            c[key] = c.get(key, 0) + val
        return Formal({k: v for k, v in c.items() if v})

    __radd__ = __add__

    def __mul__(self, other):
        assert isinstance(other, int)
        return Formal({k: other*v for k, v in self.terms.items()})

    __rmul__ = __mul__

    def __neg__(self):
        return self * (-1)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)


def traced_star(w, m, t, q, R, formal=False):
    """Use identical operations for integer evaluation and formal substitution."""
    n = len(w)
    assert all(abs(a) <= R for row in w for a in row)
    U = n*R
    L = (2*U).bit_length()
    B = 1 << L
    K = B**n
    gaps, values = [], []

    def hinge(v):
        index = len(gaps)
        if formal:
            gaps.append(v.terms if isinstance(v, Formal) else {})
            return Formal({index: 1})
        gaps.append(v)
        return max(0, v)

    def threshold(v):
        return hinge(3*v+2) - hinge(3*v+1)

    def mask(bit, value, limit):
        return hinge(value + limit*(bit-1)) - hinge(-value + limit*(bit-1))

    best = None
    for sel, flag in product(range(t), range(-1, q)):
        def tag(i):
            if i < t:
                return int(i == sel)
            if i < t+q:
                return int(i == t+flag)
            if i < t+q+m:
                return threshold(w[sel][i] + w[-1][-1])
            if i < t+q+2*m and flag >= 0:
                return threshold(w[t+flag][i] + w[-1][-1])
            return 0

        packed = U * sum(B**j for j in range(n))
        for i in range(n):
            row = sum(B**j * w[i][j] for j in range(i, n))
            packed += mask(tag(i), row, K)
        score = 0
        for j in reversed(range(n)):
            digit = 0
            for l in reversed(range(L)):
                power = 1 << (j*L+l)
                z = threshold(packed-power)
                packed -= power*z
                digit += (1 << l)*z
            score += mask(tag(j), digit-U, U)
        if not formal:
            assert packed == 0
        values.append(score)
        best = score if best is None else best + hinge(score-best)
    assert len(gaps) <= t*(q+1)*(8*n+2*n*L+1)
    return best, values, gaps


def cut_ranks(gaps):
    """Exact row reduction of every past-to-future gap block.

    Moving the cut back projects the old span and adjoins just one new row.
    Use minimum-column pivots so deleting the last column preserves pivots
    except for a possible final unit row.
    """
    basis = {}
    ranks = []
    for k in reversed(range(len(gaps))):
        for v in basis.values():
            v.pop(k, None)
        basis.pop(k, None)
        row = {j: Fraction(a) for j, a in gaps[k].items() if a}
        assert all(j < k for j in row)
        while row:
            j = min(row)
            s = row[j]
            if j not in basis:
                basis[j] = {l: a/s for l, a in row.items()}
                break
            for l, x in basis[j].items():
                row[l] = row.get(l, 0) - s*x
                if not row[l]:
                    del row[l]
        ranks.append(len(basis))
    assert ranks[-1] == 0 and max(ranks) <= 8
    return ranks[::-1]


def controls():
    rng = Random(7309)
    m = t = q = 2
    rows = list(product((0, 1), repeat=m))
    P = 512
    R = 6*P + 1
    changed = 0
    ties = 0
    for words in product(rows, repeat=t+q):
        A, C = words[:t], words[t:]
        center = chart(A, C, [[1, 2], [3, 4]], P)
        other = chart(A, C, [[2, 2], [3, 4]], P)
        perturbed = [[a + rng.randrange(-1, 2) if j >= i else 0
                      for j, a in enumerate(row)] for i, row in enumerate(center)]
        traces = []
        for w in (center, other, perturbed):
            target = star_values(A, C, w)
            best, values, trace = traced_star(w, m, t, q, R)
            assert values == target and best == max(target)
            if w is not perturbed:
                assert values == [P]*6
                traces.append(trace)
            else:
                ties += int(values.count(best) > 1)
        if A[0][0] or A[1][0]:
            assert any(x*y < 0 for x, y in zip(*traces))
            changed += 1
    print(f"256 pairs of arrays, 768 matching tests, {ties} perturbed ties")
    print(f"strict opposite signs on all {changed} required pairs of centers")
    _, _, formal = traced_star(center, m, t, q, R, formal=True)
    ranks = cut_ranks(formal)
    print(f"formal star, G = {len(ranks)}, maximum rank = {max(ranks)}, sum = {sum(ranks)}")


def rounding():
    """Stress the half-mass step on skew lattice bases, with exact rationals."""
    cases = 0
    for K in (12, 16, 40):
        for skew in (0, 10**5, 10**30):
            v0 = (K, 2*K)
            r = ((1, skew), (0, 1))
            p = [v0] + [tuple(z + K*t for z, t in zip(v0, direction)) for direction in r]
            for x, y in product(range(-5, 6), repeat=2):
                v = (Fraction(x, 7), Fraction(y, 11))
                mid = [(v[i] + Fraction(sum(z[i] for z in p), 3))/2 for i in range(2)]
                a = (mid[0]-v0[0])/K
                b = (mid[1]-v0[1])/K - skew*a
                z = [floor(K*c) for c in (a, b)]
                loss = [c - Fraction(j, K) for c, j in zip((a, b), z)]
                mass = [Fraction(1, 6) + sum(loss)] + [Fraction(1, 6)-s for s in loss]
                assert min(mass) >= 0 and sum(mass) == Fraction(1, 2)
                for i in range(2):
                    integer = v0[i] + sum(z[j]*r[j][i] for j in range(2))
                    assert integer == v[i]/2 + sum(mass[j]*p[j][i] for j in range(3))
                cases += 1
    print(f"exact barycentric rounding, {cases} instances")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run these checks")
    controls()
    rounding()
