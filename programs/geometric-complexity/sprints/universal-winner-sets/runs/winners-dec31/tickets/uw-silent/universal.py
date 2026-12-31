"""Exact finite tests of selector separation, mass mixing and support guards."""
from fractions import Fraction as F
from itertools import product

n, r, k = 4, 2, 4
d = n - r
H = 3
colors = [(0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0)]
centers = [v for v in product((-1, 0, 1), repeat=n) if v.count(0) == r]
words = list(product((0, 1), repeat=n))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def parity(h, x):
    return sum((sum(v for v, c in zip(x, h) if c == j) % 2) << j for j in range(r))


def good(h, w):
    return {c for c, v in zip(h, w) if not v} == set(range(r))


def test_masks():
    positions = [(j, v) for j, h in enumerate(colors) for v in centers if good(h, v)]
    step = F(1, 2*n*H)
    count, differences = 0, 0
    for w in centers:
        j = max(i for i in range(H) if good(colors[i], w))
        c = 1 + (j+1)*step
        for i, v in positions:
            scale = 1 + (i+1)*step
            gap = c*d - scale*dot(v, w)
            if i != j:
                assert gap >= F(1, 4*H)
            else:
                err = sum(x != 0 and x != y for x, y in zip(w, v))
                assert gap >= err
                assert sum(abs(x-y) for x, y in zip(w, v)) <= 3*err
            count += 1
        xs = [x for x in words if all(not a or (a == 2*b-1) for a, b in zip(w, x))]
        slots = [parity(colors[j], x) for x in xs]
        assert sorted(slots) == list(range(k))
        # All guard rows have the same strict support for all k word evaluations.
        for i, b in product(range(n), range(2)):
            control = int(w[i] != 2*b-1)
            for x in xs:
                for g in (-1, 0, 1):
                    e = g*(x[i]-b)
                    assert (8*control > abs(e)) == bool(control)
                    assert (16*control > abs(2*e)) == bool(control)
        # All 15 winner patterns. A fresh padded translation, possibly losing.
        t = F(7, 3)
        for subset in range(1, 1 << k):
            loss = [0 if subset >> u & 1 else u+1 for u in range(k)]
            mu = [F(i+1, 10) for i in range(k)]
            for u in slots:
                m = [(int(i == u)+t*mu[i])/(1+t) for i in range(k)]
                assert (1+t)*dot(loss, m) == loss[u] + t*dot(loss, mu)
                differences += 1
    print("centers, marker comparisons, padded readings:", len(centers), count, differences)


def test_signed():
    # Explicit signed inactive class, canceled in one shared slot.
    active = [F(3, 8), F(1, 8), F(1, 8), F(1, 8)]
    other = [F(-1, 8), F(3, 8), 0, 0]
    mass = [a+b for a, b in zip(active, other)]
    assert sum(active) == F(3, 4) and sum(other) == F(1, 4)
    assert min(other) < 0 <= min(mass) and sum(mass) == 1
    for a in product((0, 1), repeat=k):
        for b in product((0, 1), repeat=k):
            assert abs(dot(active, a) + dot(other, b) - dot(mass, a)) <= 2*(k+1)*sum(other)
    print("signed feature comparisons:", 4**k)


def test_guards():
    count = 0
    # One additional coordinate represents an off-singleton price.
    for raw in product(range(-2, 3), repeat=n+1):
        u = max(map(abs, raw))
        top = sum(sorted(map(abs, raw[:n]), reverse=True)[:d])
        assert top == max(dot(raw[:n], w) for w in centers)
        dist = min(sum(abs(x-u*y) for x, y in zip(raw, (*w, 0))) for w in centers)
        assert dist == d*u + sum(map(abs, raw)) - 2*top
        count += 1
    # Check switches including exact branch ties. Each branch retains all winners.
    ties = 0
    for q, z, val in product(range(-2, 3), repeat=3):
        assert max(q+val, z+val) == max(q, z)+val
        assert [s for s in (q, z) if s+val == max(q+val, z+val)] == [
            s for s in (q, z) if s == max(q, z)]
        ties += q == z
    print("guard distances, branch ties:", count, ties)


if __name__ == "__main__":
    test_masks()
    test_signed()
    test_guards()
