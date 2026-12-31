"""Fixed transverse tests of the published triangle, with no input instance.

Readings are three integer values, not symbolic jets. No graph is emitted.
At every maximum compare its slots at both ends of each half-interval.
"""

from collections import Counter
from itertools import combinations
from typing import NamedTuple


class Triple(NamedTuple):
    left: int
    center: int
    right: int

    def jump(self):
        return self.left + self.right - 2*self.center


Z = Triple(0, 0, 0)
visits = Counter()


def earlier(v):
    assert v.jump() % 2 == 0
    return v


def add(x, y):
    visits["additions"] += 1
    return earlier(Triple(x.left+y.left, x.center+y.center, x.right+y.right))


def upper(x, y, *, sample=False, final=False):
    dl, dc, dr = x.left-y.left, x.center-y.center, x.right-y.right
    # Common maximizing slot at both ends of each half. With affine slots
    # on each half this certifies exact linearity, including flat ties.
    if dc > 0:
        assert dl >= 0 and dr >= 0
    if dc < 0:
        assert dl <= 0 and dr <= 0
    if sample:
        assert (dl == dc == dr == 0) or min(dl, dc, dr) > 0 or max(dl, dc, dr) < 0
        if dc == 0:
            visits["shifted flat ties"] += 1
    v = Triple(*(max(a, b) for a, b in zip(x, y, strict=True)))
    if final:
        return v
    visits["earlier maxima"] += 1
    return earlier(v)


class Both(NamedTuple):
    p: Triple
    n: Triple = Z

    def net(self):
        return Triple(*(a-b for a, b in zip(self.p, self.n, strict=True)))

    def __neg__(self):
        return Both(self.n, self.p)

    def __add__(self, other):
        return Both(add(self.p, other.p), add(self.n, other.n))

    def __sub__(self, other):
        return self + (-other)

    def times(self, k):
        # Inspect all partial sums, including the negative components.
        assert k > 0
        acc = self
        for digit in bin(k)[3:]:
            acc = acc + acc
            if digit == "1":
                acc = acc + self
        return acc


O = Both(Z)


def high(x, y, sample=False):
    p = upper(add(x.p, y.n), add(y.p, x.n), sample=sample)
    return Both(p, add(x.n, y.n))


def low(x, y):
    return -high(-x, -y)


def mag(x):
    return high(x, -x)


def clip(w, t):
    return high(-w, low(w, t))


# Six comparisons of the published planar triangle. Its two companion
# readings use one sum, two doublings and two more sums. Use s = 11.
B = 2**13
T = B**3
H = 1 + 2*B*T
J = 1 + 2*B*T**2
K = 12*H + 1
ALPHA = tuple(T**(4*i) for i in range(6))
M = 12*ALPHA[-1]*J**2
N = 2**(4*M.bit_length())


def readings(a, b, sample):
    x, copy = high(a, O, sample), high(a, O, sample)
    z = high(x, copy, sample)
    h, y = high(z, a, sample), high(b, O, sample)
    tri = high(h, y, sample)
    return (a, a, x-copy, z-a, b, h-y), tri, h+y


def guard(a, b):
    # The closed comparison records also include the triangle itself.
    a, b = a+a, b+b
    gaps, _, _ = readings(a, b, False)
    q = tuple(g.times(3) for g in gaps)
    trials = [high(mag(a), mag(b)).times(8)] + [mag(g) for g in gaps]
    rho = O
    for r in trials:
        c = r
        send, read = [], []
        for g in q:
            size = mag(g)
            c = low(c, high(O, high(r-size, size-(r+r))))
            send.append(high(O, g-r).times(M))
            read.append(high(O, (r+r)-size).times(M))

        def probe(s, t):
            x, copy = clip(send[0], s), clip(send[1], s)
            z = copy + clip(send[2], x-copy)
            h = s + clip(send[3], z-s)
            y = clip(send[4], t)
            raw = (s, s, x-copy, z-s, t, h-y)
            return [clip(w, v) for w, v in zip(read, raw, strict=True)]

        def weighted(t):
            vals = probe(r, r.times(t))
            return sum((v.times(w) for v, w in zip(vals, ALPHA, strict=True)), O)

        u, v = weighted(T), weighted(T**2)
        obs = probe(u-v, u.times(T**2)-v.times(T))
        size = sum((mag(x) for x in obs), O)
        passed = high(O, low(c, r-size))
        rho = high(rho, passed)
        # Independent rank via frozen coefficients, not clipped probes.
        for pos in range(3):
            radius = r.net()[pos]
            if c.net()[pos] <= 0:
                assert passed.net()[pos] == 0
                continue
            vals = [f.net()[pos] for f in q]
            assert all(abs(value) < radius or abs(value) > 2*radius for value in vals)
            x = int(vals[0] > 2*radius)
            h = x if vals[3] > 2*radius else 1
            y = int(vals[4] > 2*radius)
            rows = [(1, 0), (1, 0), (0, 0), (x-1, 0), (0, 1), (h, -y)]
            small = [row for row, val in zip(rows, vals, strict=True) if abs(val) < radius]
            rank2 = any(i*l != j*k for (i, j), (k, l) in combinations(small, 2))
            assert (size.net()[pos] >= radius) == rank2
            assert (passed.net()[pos] > 0) != rank2
            visits["rank two" if rank2 else "low rank"] += 1
    return rho


def experiment(a, b, da, db, expected):
    x = Both(Triple(N*a-da, N*a, N*a+da))
    y = Both(Triple(N*b-db, N*b, N*b+db))
    rho = guard(x, y)
    assert (rho.net().center > 0) == bool(a or b)

    def shifted(delta, sign):
        shift = rho if sign > 0 else -rho
        _, tri, extra = readings(x.times(K+delta)+shift, y.times(K+delta)+shift.times(T),
                                 bool(a or b))
        return tri, tri.times(3)+extra.times(2)

    def differences(sign):
        near, far = shifted(1, sign), shifted(0, sign)
        return tuple(u-v for u, v in zip(near, far, strict=True))

    minus, plus = differences(-1), differences(1)
    labels = []
    for i, (l, r) in enumerate(zip(minus, plus, strict=True)):
        common = add(l.n, r.n)
        first = add(add(l.p, r.n), common)
        second = add(add(r.p, l.n), common)
        root = upper(first, second, final=True)
        for pos, (u, v) in enumerate(zip(x.p, y.p, strict=True)):
            # A fixed slice of the tetrahedron at pair price -8N.
            assert u + v - 8*N < 0
            tri = max(0, u, v)
            f = tri if i == 0 else 3*tri + 2*(max(0, u)+max(0, v))
            assert root[pos] == f + 2*common[pos]
            assert root[pos] % 2 == tri % 2
        assert first.jump() == second.jump() == 2*common.jump()
        gap = tuple(s-t for s, t in zip(second, first, strict=True))
        if expected[i]:
            assert gap == (-expected[i], 0, expected[i])
        else:
            assert gap == (0, 0, 0)
        assert root.jump() == first.jump() + expected[i]
        assert l.net().jump() == r.net().jump() == 0
        labels.append(gap)
    return labels


def main():
    # Slope differences use an oriented unit coordinate. The fourth vertex
    # of C_2 is strictly inactive in this patch.
    first = experiment(0, -1, 1, 0, (1, 5))
    second = experiment(-1, 0, 0, 1, (1, 5))
    third = experiment(1, 1, 0, 1, (1, 3))
    middle = experiment(1, -1, 1, 0, (0, 0))
    for i in (0, 1):
        # Three prices in the same winning cone of the triangle.
        assert first[i][2] > middle[i][1] == 0 > third[i][0]
    print("slot differences on the three rays", first, second, third)
    # Inactive hinge in the triangle, extra even bend in its companion.
    experiment(0, 1, 1, 0, (0, 2))
    experiment(1, 0, 0, 1, (0, 2))
    # At the excluded triple tie check only values (no transverse claim).
    experiment(0, 0, 0, 0, (0, 0))
    assert all(visits[k] for k in ("shifted flat ties", "rank two", "low rank"))
    print("fixed test occurrences", dict(sorted(visits.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    main()
