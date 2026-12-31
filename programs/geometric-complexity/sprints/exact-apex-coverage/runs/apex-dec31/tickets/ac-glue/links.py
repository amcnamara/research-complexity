"""Exact local tests on the four prescribed incident patches in links.md.

Rows are gradients of homogeneous linear forms. Test comparisons at the
center plus a formal positive infinitesimal times a prescribed tangent.
Every auxiliary tie must be an equality of the full ambient linear forms.
No sampling of words, chambers or break locations.
"""
from fractions import Fraction as Q
from itertools import combinations, product


class Row(tuple):
    def __add__(self, other):
        return Row(x + y for x, y in zip(self, other, strict=True))

    def __sub__(self, other):
        return Row(x - y for x, y in zip(self, other, strict=True))

    def __mul__(self, a):
        return Row(x * a for x in self)

    __rmul__ = __mul__

    def at(self, z):
        return sum(x * y for x, y in zip(self, z, strict=True))


a, x, y, h = basis = tuple(Row(int(i == j) for i in range(4)) for j in range(4))
zero = a - a
v = (1024, 32, 1, 0)
u = (1, 5, 7, 0)
W = 4096
NMAX = 7


def old(inputs, compare, stop=None):
    """In order M, A, B, C, C', C'', D. Return raw gaps and sum of values."""
    height, left, right, _ = inputs
    gaps, values = [], []

    def add(l, r):
        gaps.append(l - r)
        # The probes need the two inputs at stop but not its own maximum.
        if stop is not None and len(gaps) > stop:
            return zero
        values.append(compare(l, r))
        return values[-1]

    m = add(left, right)
    add(height + m, left)
    add(height + m, right)
    c = add(height, left)
    add(c, c)
    add(2 * height, 2 * left)
    add(height, right)
    if stop is not None:
        return gaps[:stop + 1]
    return gaps, sum(values, zero), values


def displaced(direction, d, m=1):
    return tuple(m * e + t * d for e, t in zip(basis, direction, strict=True))


class Patch:
    def __init__(self, tangent):
        self.tangent = tangent
        self.comparisons = self.identities = self.shrinks = self.invalid = 0

    def key(self, row):
        return (-row[3], row.at(self.tangent))

    def large(self, l, r):
        self.comparisons += 1
        if self.key(l) == self.key(r):
            assert l == r, (self.tangent, l, r, self.comparisons)
            self.identities += 1
        return l if self.key(l) > self.key(r) else r

    def small(self, l, r):
        return l + r - self.large(l, r)

    def absolute(self, l):
        return self.large(l, -1 * l)

    def fold(self, z, d, square, size=16 * W):
        assert self.key(-size * d) <= self.key(z) <= self.key(size * d)
        w = self.absolute(z)
        if size == 1:
            return w if square else self.small(w, d - w)
        m = size // 2
        result = self.fold(w - m * d, d, square, m)
        return result + 2*m*w - m*m*d if square else result

    def radius(self):
        # Only H_empty, H_1, H_2 are protected in this test. This
        # transverse anchor stays nonzero at the three-way base tie.
        d = self.absolute(h + 8*x)
        for j in range(NMAX):
            def probe(lam, tilt):
                direction = tuple(lam*r + tilt*s for r, s in zip(v, u, strict=True))
                return old(displaced(direction, d), self.large, j)

            def product(l, r):
                return Q(1, 4)*(self.fold(l+r, d, True) - self.fold(l-r, d, True))

            lam = Q(5, 2) + Q(1, 2**(15+2*j))
            raw, moved, tilted = probe(lam, 0), probe(lam+1, 0), probe(lam, 1)
            X = [l - r for l, r in zip(moved, raw, strict=True)]
            Y = [l - r for l, r in zip(tilted, raw, strict=True)]
            clip = [self.large(-8*W*d, self.small(8*W*d, z)) for z in raw]
            defects = [self.fold(X[i], d, False) + self.fold(Y[i], d, False)
                       + self.absolute(raw[i] - clip[i]) for i in range(j+1)]
            bound = d
            for i in range(j):
                E = defects[i] + defects[j]
                self.invalid += E != zero
                U = product(X[i], clip[j]) - product(X[j], clip[i])
                V = product(X[i], Y[j]) - product(X[j], Y[i])
                R = E + self.absolute(U + Q(3, 8)*E)
                R += self.large(zero, d - self.absolute(V + Q(5, 8)*E) + Q(7, 8)*E)
                assert self.key(R) > (0, 0)
                bound = self.small(bound, Q(17+i, 32)*R)
            self.shrinks += bound != d
            d = Q(1, 32*W*W)*bound
            assert self.key(d) > (0, 0)
        return d

    def check(self, normal, multiplicities):
        def old_side(sign):
            def cmp(l, r):
                if self.key(l) == self.key(r):
                    assert l-r == (l-r)[0]*normal
                    return l if sign*(l-r).at(v) > 0 else r
                return l if self.key(l) > self.key(r) else r
            return old(basis, cmp)[1:]

        plus, top = old_side(1)
        minus, bottom = old_side(-1)
        assert [l-r for l, r in zip(top, bottom, strict=True)] == [
            m*normal for m in multiplicities]
        d = self.radius()
        scale = 2**1024
        R, p = scale*d, 5*scale+7
        assert all(Q(c).denominator == 1 for c in R)

        def corrected(sign):
            def Y(m):
                def F(k):
                    return old(displaced(v, sign*k*R, m), self.large)[1]
                return 3*F(2)-2*F(3)
            return p*Y(p) - (p-1)*Y(p+1)

        assert corrected(1) == plus and corrected(-1) == minus
        assert plus - minus == sum(multiplicities)*normal
        assert self.key(plus) == self.key(minus)
        return self.comparisons, self.identities, self.shrinks, self.invalid


def bands():
    # Isolate the final input in each possible rank or let it meet a tie.
    # This check uses only K >= g and M >= 2g from the scalar inequalities.
    g, K = 4, 5
    M = 2*g*(K+1)**g
    H = (M+1)*K + 2*g
    choices = (0, Q(1, 2*H), Q(1, H), 1, M, M+Q(1, 3), M+2)
    counts = [0]*g
    full = 0
    for others in product(choices, repeat=g-1):
        R = others + (1,)
        y = [0] + sorted(R)
        b = [max(0, y[j]-K*y[j-1]) for j in range(1, g+1)]
        p = [2*g*r - sum(min(b[l], max(0, r-K*y[l])) for l in range(g)) for r in R]
        at = []
        for j in range(1, g+1):
            t = max(0, 1-H*y[j-1])
            if j < g:
                t = min(t, max(0, y[j+1]-M))
            if not t:
                continue
            assert y[j] == 1 and y[j-1] < 1 and (j == g or 1 < y[j+1])
            counts[j-1] += 1
            full += t == 1
            at.append(j)
            for i, r in enumerate(R):
                F = min(p[i], M*b[j-1])
                G = M*b[j-1] - F
                f = (2*g-1)*t if i == g-1 else M*min(t, max(0, r-1))
                q = M*t-f
                assert 0 <= f <= F and 0 <= q <= G
                assert f == t*((2*g-1) if i == g-1 else M*int(r > 1))
                if t == 1:
                    assert (F,G) == (f,q)
        assert len(at) <= 1
    assert all(counts)
    print("bands", len(choices)**(g-1), counts, full)


def links():
    # Check the two rates on every possible nonzero signed gap row.
    gaps = (x-y, a, a+x-y, a+y-x, a-x, 2*(a-x), a-y)
    for L in gaps:
        assert abs(L.at(u)) < abs(L.at(v)) <= W
    for L, M in combinations(gaps, 2):
        parallel = all(L[i]*M[j] == L[j]*M[i] for i, j in combinations(range(4), 2))
        assert (L.at(v)*M.at(u) == L.at(u)*M.at(v)) == parallel
    cases = [
        ((0, -2, -5, 0), a, (0, 1, 0, 0, 0, 0, 0)),
        ((0, -5, -2, 0), a, (0, 0, 1, 0, 0, 0, 0)),
        ((3, 3, -2, 0), a-x, (0, 0, 0, 1, 1, 2, 0)),
        ((3, -2, 3, 0), a-y, (0, 0, 0, 0, 0, 0, 1)),
    ]
    for tangent, normal, counts in cases:
        print(tangent, Patch(tangent).check(normal, counts))


if __name__ == "__main__":
    links()
    bands()
