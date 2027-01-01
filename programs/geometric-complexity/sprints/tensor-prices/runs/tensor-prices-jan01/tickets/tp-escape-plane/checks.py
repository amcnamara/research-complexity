"""Exact structural controls for hit.md and plane.md. No matrix optimization."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, factorial


def labels(bits):
    return [i for i in range(bits.bit_length()) if bits & (1 << i)]


def subsets(bits):
    sub = bits
    while sub:
        yield sub
        sub = (sub - 1) & bits
    yield 0


def masks(k, r):
    return [sum(1 << i for i in row) for row in combinations(range(k), r)]


def g(j):
    return (j - 1) * (j - 2) // 2


def phase_tests():
    # Evaluate R at rational a^2 by the Chebyshev recurrence. Brackets
    # are fixtures only. The proof uses exact equality by continuity.
    def read(m, a2, x):
        if not x:
            return F(0)
        v = 1 - 2 * a2 * x
        old, now = F(1), v
        for _ in range(1, m):
            old, now = now, 2 * v * now - old
        return (1 - now)**2 / (4 * x)

    total = 0
    for s in [3, 4, 5, 8, 12, 19, 27, 31, 36, 64, 90, 121, 196, 324, 1024]:
        m = max(8, 1 + isqrt(16 * s - 1))
        lo, hi = F(9, 10 * m)**2, F(11, 10 * m)**2

        def diff(a2):
            return read(m, a2, 1) - read(m, a2, 2)

        assert diff(lo) < 0 < diff(hi)
        for _ in range(12):
            mid = (lo + hi) / 2
            if diff(mid) <= 0:
                lo = mid
            else:
                hi = mid
        assert diff(lo) <= 0 <= diff(hi)
        for a2 in (lo, hi):
            at1 = read(m, a2, 1)
            assert at1 > F(1, 3)
            for x in [F(j, 10) for j in (0, 4, 9, 10, 11, 15, 19, 20, 21, 28, 30)] + [s]:
                assert (x-1) * (x-2) * (at1 - read(m, a2, x)) >= 0
                total += 1
    # Check the strict trigonometric estimates by rational Taylor bounds.
    def partial(z, degree):
        return sum((-1)**j * z**(2*j + 1) / factorial(2*j + 1)
                   for j in range((degree+1)//2))

    assert F(78, 100) < partial(F(9, 10), 7)
    assert partial(F(9, 10), 5) < F(79, 100)
    assert partial(F(11, 10), 7) > F(88, 100)
    assert F(127, 100)**2 < 2 * F(9, 10)**2
    assert partial(F(127, 100), 7) > F(95, 100)
    return total


def center_tests():
    # Reduced fixture t=3, s=4 for the inclusion and cap comparisons.
    k, t, s = 7, 3, 4
    vs = [a for a in range(1 << k) if a.bit_count() <= t]
    zeta = [[int((a & b) == b) for b in vs] for a in vs]
    inverse = [[z * (-1)**(a ^ b).bit_count() for b, z in zip(vs, row)]
               for a, row in zip(vs, zeta)]
    tested = 0
    for matrix, partner in [(zeta, inverse), (inverse, zeta)]:
        for i, row in enumerate(matrix):
            for j, col in enumerate(zip(*partner)):
                assert sum(x*y for x, y in zip(row, col)) == (i == j)
                tested += 1
    counts = Counter(u for a in vs for u in subsets(a))
    for i in vs:
        for j in vs:
            base = sum((a & (i | j)) == (i | j) for a in vs)
            cap = sum(s - a.bit_count() for a in vs if (a & (i | j)) == (i | j))
            assert cap >= base == counts[i | j]
            assert cap == s*counts[i | j] - sum(counts[i | j | 1 << l] for l in range(k))
            tested += 1
    return tested


def reflection():
    total = 0
    for n in range(1, 12):
        seen = set()
        for b in product([0, 1], repeat=n):
            t = v = 0
            for i, bit in enumerate(reversed(b)):
                w = 1 << i
                a = w+t
                assert a >= 1
                t, v = (2*bit-1)*a, w*w + 2*w*t + v
                assert t*t == v
                for other in (0, 1):
                    assert ((2*other <= a+t and 2*(1-other) <= a-t) == (bit == other))
                total += 1
            seen.add(t)
        assert seen == set(range(1-(1 << n), 1 << n, 2))
    return total


def lattice():
    # Unscaled integer array fixtures with every label subset at r=3.
    # Multiplying the acceptance tolerance by RM avoids constructing M.
    r, k = 3, 9
    edges = list(combinations(range(k), 2))
    forced = [0 for _ in edges]
    fields = [(0, 0), (1, 1), (2**101+1, 2**101+1)]
    assert all([a-b for _ in edges] == forced for a, b in fields)
    neg = [-int(e == (0, 1)) for e in edges]
    pos = [1 + r**4 * int(e in [(0, 1), (2, 3)]) for e in edges]
    assert all(x > 0 for x in pos)
    R = r*(r-1)
    checked = tied = 0
    for A in masks(k, r):
        inp = [int((A >> i) & (A >> j) & 1) for i, j in edges]
        for W in range(1 << k):
            j = (A & W).bit_count()
            assert j*(j-1)*(j-2) == 6*comb(j, 3)
            for a, b in product([0, 1], repeat=2):
                exact = b*(1-a)*2*sum(inp) + sum(
                    ((a-b)*r*((W >> u & 1) + (W >> v & 1))
                     + R*((W >> u & 1) * (W >> v & 1))) * val
                    for (u, v), val in zip(edges, inp) if val)
                assert exact == R*(b*(1-a)+(a-b)*j+comb(j, 2)) >= 0
                tied += exact == 0
                checked += 1
    W = {0, 2}
    assert 2*sum(pos) + sum(
        (R*int(i in W and j in W) - r*((i in W)+(j in W)))*val
        for (i, j), val in zip(edges, pos)) == -R*22
    assert neg[0] == -1
    for k in [9, 12, 33, 100, 1000]:
        for w in range(k+1):
            assert -1 + (1+w+comb(w, 2))*F(3, 8*(k+1)**2) < 0
    return checked, tied


def missed():
    # One unnormalized law on three disjoint four-masks with a cap of three.
    # Include exact equality between the extra missed-trace budget and the
    # contribution from masks hit at least three times.
    k, s = 12, 3
    law = {15: 3, 15 << 4: 4, 15 << 8: 1}
    full = (1 << k) - 1
    passed = equality = zero = 0
    for U in [0, 1, 3, 7, 15, 0x70, 0x700, 0x111, 0x131, 0x333, 0x777]:
        for D in subsets(full ^ U):
            T = G = loss = 0
            trace = Counter()
            for A, w in law.items():
                j = (A & U).bit_count()
                loss += w*g(j)
                G += w*(j >= 3)
                if j:
                    continue
                c = A & D
                l = c.bit_count()
                if l <= s:
                    trace[c] += w
                else:
                    T += l*w
                    for sub in subsets(c):
                        if sub.bit_count() == s:
                            trace[sub] += F(w, comb(l-1, s-1))
            if T > s*G:
                continue
            equality += T == s*G and T > 0
            zero += loss == 0
            assert sum(trace.values()) <= loss
            for i in labels(D):
                dem = sum(w * (1-(A & U).bit_count())
                          for A, w in law.items() if A >> i & 1)
                assert sum(w for A, w in trace.items() if A >> i & 1) >= dem
            for i, j in combinations(labels(D), 2):
                mass = lambda table: sum(w for A, w in table.items() if (A >> i) & (A >> j) & 1)
                assert mass(trace) <= mass(law)
            passed += 1
    assert equality and zero
    return passed, equality, zero


if __name__ == "__main__":
    print("phase samples", phase_tests())
    print("center equalities", center_tests())
    print("reflection steps", reflection())
    print("word signs and ties", lattice())
    print("trace budgets, positive equality, zero loss", missed())
