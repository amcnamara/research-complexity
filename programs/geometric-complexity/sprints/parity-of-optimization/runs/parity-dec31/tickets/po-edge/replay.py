"""Exact two-sided slope audit on three fixed planar controls.

Only integer operations on values and one-sided slopes. A scalar multiple
abbreviates its binary addition chain. There is no input graph or price API.
"""
from collections import Counter
from itertools import combinations, product
from typing import NamedTuple


class Jet(NamedTuple):
    value: int
    lo: int
    hi: int

    def __add__(self, other):
        return Jet(self.value + other.value, self.lo + other.lo, self.hi + other.hi)

    def scale(self, c):
        return Jet(c*self.value, c*self.lo, c*self.hi)

    def jump(self):
        return self.hi - self.lo


ZERO = Jet(0, 0, 0)
counts = Counter()


def top(a, b):
    if a.value == b.value:
        return Jet(a.value, min(a.lo, b.lo), max(a.hi, b.hi))
    return a if a.value > b.value else b


class Pair(NamedTuple):
    p: Jet
    n: Jet = ZERO

    def net(self):
        return self.p + self.n.scale(-1)

    def __neg__(self):
        return Pair(self.n, self.p)

    def __add__(self, q):
        return Pair(self.p + q.p, self.n + q.n)

    def __sub__(self, q):
        return self + (-q)

    def scale(self, c):
        assert c >= 0
        return Pair(self.p.scale(c), self.n.scale(c))


O = Pair(ZERO)


def high(a, b, *, sample=False):
    # Physical cross slots. Check stability only at nonzero wall tests.
    left, right = a.p + b.n, b.p + a.n
    result = Pair(top(left, right), a.n + b.n)
    assert result.net() == top(a.net(), b.net())
    if sample:
        if left.value == right.value:
            counts["sample open ties"] += 1
            assert left == right
        for t in (left, right, result.p, result.n):
            assert t.jump() % 2 == 0
        counts["sample maxima"] += 1
    elif sample is False:  # Doubled guard. None denotes an unrestricted sample.
        for t in (left, right, result.p, result.n):
            assert t.lo % 2 == t.hi % 2 == 0
        counts["guard maxima"] += 1
    return result


def low(a, b):
    return -high(-a, -b)


def absolute(a):
    return high(a, -a)


def clip(a, t):
    return high(-a, low(a, t))


def fixed_gaps(a, b, sample=False):
    # Repeated hinges, a flat comparison, a half-plane tie,
    # a second independent hinge and a triangle.
    u = high(a, O, sample=sample)
    v = high(a, O, sample=sample)
    z = high(u, v, sample=sample)
    h = high(z, a, sample=sample)
    y = high(b, O, sample=sample)
    return (a, a, u-v, z-a, b, h-y), h, y


def controls(a, b, sample):
    _, h, y = fixed_gaps(a, b, sample)
    return h+y, h.scale(3)+y.scale(2), high(h, y, sample=sample)


# Small constants certify these six fixed gaps. All formal rows have
# coordinates in {-1,0,1}, including on unreachable choices.
B = 4
T = B**3
V, W = (1, T), (1, T**2)
WEIGHTS = [T**(4*i) for i in range(6)]
H = 1 + 2*B*max(V)
J = 1 + 2*B*max(W)
M = 12*max(WEIGHTS)*J**2
K = 12*H + 1


def frozen_rows(mask):
    u, v = mask[:2]
    z = u if mask[2] else v
    h = z if mask[3] else 1
    return ((1, 0), (1, 0), (u-v, 0), (z-1, 0), (0, 1), (h, -mask[4]))


def audit_radius(a, b):
    # Start at doubled *inputs* before taking any maximum.
    a, b = a.scale(2), b.scale(2)
    gaps, _, _ = fixed_gaps(a, b)
    q = [g.scale(3) for g in gaps]
    cap = high(absolute(a), absolute(b)).scale(8)
    result = O
    for r in [cap, *(absolute(g) for g in gaps)]:
        c = r
        pass_bounds, read_bounds = [], []
        for s in q:
            v = absolute(s)
            c = low(c, high(O, high(r-v, v-r.scale(2))))
            pass_bounds.append(high(O, s-r).scale(M))
            read_bounds.append(high(O, r.scale(2)-v).scale(M))

        def probe(x, y):
            u, v = clip(pass_bounds[0], x), clip(pass_bounds[1], x)
            z = v + clip(pass_bounds[2], u-v)
            h = x + clip(pass_bounds[3], z-x)
            slots = (x, x, u-v, z-x, y, h-clip(pass_bounds[4], y))
            return [clip(bound, d) for bound, d in zip(read_bounds, slots, strict=True)]

        def weighted(vec):
            obs = probe(r.scale(vec[0]), r.scale(vec[1]))
            return sum((o.scale(t) for o, t in zip(obs, WEIGHTS, strict=True)), O)

        u, v = weighted(V), weighted(W)
        z = sum((absolute(d) for d in probe(u-v, u.scale(W[1])-v.scale(V[1]))), O)
        trial = high(O, low(c, r-z))
        result = high(result, trial)
        radius = r.net().value
        if c.net().value > 0:
            values = [s.net().value for s in q]
            assert radius > 0 and all(abs(t) < radius or abs(t) > 2*radius for t in values)
            rows = frozen_rows([int(t > 2*radius) for t in values])
            small = [n for n, t in zip(rows, values, strict=True) if abs(t) < radius]
            rank2 = any(i*l != j*k for (i, j), (k, l) in combinations(small, 2))
            assert (z.net().value >= radius) == rank2
            assert (trial.net().value == 0) == rank2
            counts["rejected rank two" if rank2 else "passed rank at most one"] += 1
        else:
            assert trial.net().value == 0
    return result


def check(a, b, consecutive):
    x, y = top(a, ZERO), top(b, ZERO)
    old = (x+y, x.scale(3)+y.scale(2), top(x, y))
    rho = audit_radius(Pair(a), Pair(b))
    wall = (a.value, b.value) != (0, 0) and any(f.jump() for f in old)
    if wall:
        assert rho.net().value > 0
    samples = {}
    factor = 1 if consecutive else K
    for j in (-2, -1, 1, 2):
        scale = K + int(consecutive and abs(j) == 1)
        offset = (rho if j > 0 else -rho).scale(1 if consecutive else abs(j))
        samples[j] = controls(Pair(a.scale(scale))+offset, Pair(b.scale(scale))+offset.scale(T),
                              True if wall else None)
    for i, f in enumerate(old):
        l, r = (samples[t][i].scale(1 if consecutive else 2) - samples[2*t][i]
                for t in (-1, 1))
        assert all(g.net().value <= factor*f.value for g in (l, r))
        n = l.n + r.n
        lhs, rhs = l.p + r.n, r.p + l.n
        last = top(lhs, rhs)
        root = top(lhs+n, rhs+n)
        assert root == last+n == f.scale(factor)+n.scale(2)
        assert root.value % 2 == f.value % 2
        counts["output identities"] += 1
        if not wall or not f.jump():
            continue
        assert n.jump() % 2 == 0
        assert lhs.value == rhs.value
        assert lhs.jump() == rhs.jump() == n.jump()
        assert last.jump() == n.jump()+factor*f.jump()
        assert root.jump() % 2 == last.jump() % 2 == f.jump() % 2
        for t, expected in zip(sorted((l.net(), r.net())), (f.lo, f.hi), strict=True):
            assert t == Jet(factor*f.value, factor*expected, factor*expected)
        assert sorted(t.lo % 2 for t in (lhs+n, rhs+n)) == sorted((f.lo % 2, f.hi % 2))
        counts["odd walls" if f.jump() % 2 else "even walls"] += 1
        if n.jump():
            counts["nonzero even correction"] += 1


def audit(consecutive):
    counts.clear()
    for a, b in product(range(-2, 3), repeat=2):
        for i in (0, 1):
            check(Jet(a, 1-i, 1-i), Jet(b, i, i), consecutive)
    # Doubling after a switch leaves a physical earlier odd jump.
    u = top(Jet(0, 1, 1), ZERO)
    assert u.jump() == 1 and (u+u).jump() == 2
    assert all(counts[k] for k in ("odd walls", "even walls", "sample open ties",
                                   "nonzero even correction", "rejected rank two"))
    print("consecutive" if consecutive else "midpoint", dict(sorted(counts.items())))


if __name__ == "__main__":
    audit(False)
    audit(True)
