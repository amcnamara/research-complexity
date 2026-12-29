"""Finite exact controls for slack.md on the projected Boolean variables."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def perturbation():
    for k in range(1, 11):
        q = 2**k
        Q = q*q//2
        distances = []
        for s in range(2*q):
            w = q-s
            gap = F(w*w, 2)+F(w*(w-q), 8*q*q)
            value = F(2*s, q)-F(s*s, q*q)+F(s*w, 4*q**4)
            assert 0 <= value <= 1 and gap == Q*(1-value)
            if s in (0, q):
                assert value == int(s == q)
            distances.append(abs(gap-round(gap)))
        assert max(distances) == F(1, 2)-F(q-1, 8*q*q) == distances[q-1]
        # The scaled linear answer passes incidence alone and exceeds Q.
        n = 2*q-1
        assert (q//2)*n*comb(n-1, q-1) == Q*comb(n, q)
        assert (q//2)*n > Q
    print("Exact endpoints, range, maximum distance and incidence through k=10 passed")


def amplification():
    # r=2 with one passing block and six failing blocks at q=4.
    # On two free bits the signed failure weights at distances 1,1,2 are +,+,-.
    eps, Q = F(1, 128), 8
    real = rounded = F(0)
    for signs in product((1, 1, -1), repeat=6):
        sign = prod(signs)
        y = Q//2 + eps*sign
        assert 0 <= y <= Q and abs(y-round(y)) == eps
        real += sign*y
        rounded += sign*round(y)
    assert rounded == Q//2 and real-rounded == eps*3**6
    print("Signed error", real-rounded, "steps after a 1/128-step raw error")


def sets_of(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def restrictions():
    n, u, d = 9, 3, 2
    # Signed terms of both polarities, every triple included.
    terms = [(mask, mask & (37*mask+11), (-1)**mask*(mask % 13+1))
             for mask in range(1, 1 << n) if mask.bit_count() <= 5]
    weighted = sum(abs(c)*F(3, 2)**mask.bit_count() for mask, _, c in terms)
    losses = []
    for keep in sets_of(n, u):
        cost = sum(abs(c) for m, _, c in terms if (m & keep).bit_count() > d)
        losses.append((cost, keep))
    mean = F(sum(loss for loss, _ in losses), len(losses))
    assert 0 < mean <= weighted * F(2*u, n)**(d+1)
    best, keep = min(losses)
    assert best <= mean
    for row in range(1 << n):
        signed = [c if row & m == pattern else 0 for m, pattern, c in terms]
        retained = sum(v for (m, _, _), v in zip(terms, signed)
                       if (m & keep).bit_count() <= d)
        assert abs(sum(signed)-retained) <= best
    print(f"All {len(losses)} free sets and every row on the selected set passed")


def submasks(s):
    a = s
    while True:
        yield a
        if a == 0:
            break
        a = (a-1) & s


def inward():
    m, h, W = 12, 6, 4
    def g(x):
        w = h-x.bit_count()
        return w*w - w*(x & 1)*(((x >> 1) ^ (x >> 2)) & 1)
    # Only the first three bits are exceptional.
    def swap(x, i, j):
        return x ^ ((1 << i) | (1 << j)) if ((x >> i) ^ (x >> j)) & 1 else x
    active = {(i, j) for i, j in combinations(range(m), 2)
              if any(g(x) != g(swap(x, i, j)) for x in range(1 << m)
                     if abs(h-x.bit_count()) <= W)}
    assert active and all(i < 3 for i, j in active)
    checks = 0
    for x in range(1 << m):
        R = abs(h-x.bit_count())
        if R <= W:
            continue
        coords = [j for j in range(m) if ((x >> j) & 1) == int(x.bit_count() > h)]
        face = sum(1 << j for j in coords[:R])
        assert face.bit_count() == R
        assert all(abs(h-(x ^ a).bit_count()) < R for a in submasks(face) if a)
        for i, j in ((3, 4), (0, 1)):
            def total(f):
                return sum((-1)**a.bit_count()*(f(x ^ a)-f(swap(x ^ a, i, j)))
                           for a in submasks(face))
            assert total(g) == 0
            if i == 3 and x != swap(x, i, j):
                # A single missed value can escape the band only at full face degree.
                assert total(lambda y: g(y)+int(y == x)) == 1
                checks += 1
    assert checks
    print(f"Inward faces passed, including {checks} full-degree spike controls")


def stencils():
    def stencil(f, i):
        return f(i)-2*f(i+1)+2*f(i+3)-f(i+4)
    def third(f, i, h):
        return f(i+3*h)-3*f(i+2*h)+3*f(i+h)-f(i)
    for j in range(8):
        f = lambda t: t**j
        for i in range(-9, 10):
            assert stencil(f, i) == -third(f, i, 1)-third(f, i+1, 1)
            assert third(f, i, 2) == -sum(c*stencil(f, i+a)
                                         for a, c in enumerate((1, 2, 1)))
        if j <= 3:
            assert sum(c*f(t) for c, t in zip((-1, 9, 9, -1), (-2, 0, 2, 4))) == 16*f(1)
    for k in range(4, 13):
        u = 2**(k-1)
        assert [(a, c) for a, c in product(range(5), repeat=2)
                if a*(u+1)+c*(u-1) == 4*u] == [(2, 2)]
    assert F(9, 4)*F(1, 8) < F(1, 2)
    print("Both finite differences, even neighbours and the 1/8 control passed")


if __name__ == "__main__":
    perturbation()
    amplification()
    restrictions()
    inward()
    stencils()
