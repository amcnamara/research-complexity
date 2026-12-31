"""Exact local tests of both common-input conventions and a multi-level tree.

Ten bits suffice here for two control bits, six other bits, and two register
bits. This exercises the algebra, not the asymptotic parameter selection.
No optimality is assumed for the old graph.
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from random import Random


n, m = 8, 10
z = n
y = range(2, n)
coords = tuple((i,) for i in range(m)) + tuple(combinations(range(m), 2))
ret = [c for c in coords if c[-1] < n]
aux = [c for c in coords if c[-1] >= n]
last = (z,)
a, D = len(aux), len(coords)
leaves = list(combinations(y, 2))
r, j = (len(leaves)-1)//2, len(leaves)//3
words = [[c for c in coords if all(mask & (1 << i) for i in c)] for mask in range(1 << m)]


def support(w):
    # A fixed binary maximum over all word scores, costing 2^m - 1.
    den = lcm(*(v.denominator for v in w.values()))
    ints = {c: int(den*b) for c, b in w.items()}
    return F(max(sum(ints[c] for c in row) for row in words), den)


def projection(w, probe):
    out = {c: w[c] if c in ret else 0*w[c] for c in coords}
    if probe:
        for c in [(z,)] + [(i, z) for i in range(n)]:
            target = tuple(sorted({0, *c} - {z}))
            out[target] = out[target] + w[c]
    return out


def normal(w, probe):
    t = projection(w, probe)
    return {c: w[c]-t[c] for c in coords}


def square(probe):
    linear = {0: -probe, z: 1, z+1: 2}
    return {c: -linear.get(c[0], 0)*linear.get(c[-1], 0)*len(c) for c in coords}


def penalty(external):
    neg = {(i,) for i in range(n, m)}
    if not external:
        neg.add((1, z))
    return {c: int(external and c == (0, z)) - int(c in neg) for c in coords}


def reference(external):
    p = penalty(external)
    return {c: p[c] if c in aux else (3 if c[0] in y else -1) if len(c) == 1
            else -2*int(c[0] in y) for c in coords}


def lifted(u, external):
    p = penalty(external)
    amount = max(0, F(u[(2,)], 3))
    return {c: u[c] if c in ret else p[c]*amount for c in coords}


class Jet(tuple):
    """Parent value, two center values, base, two one-sided computations."""
    def __add__(self, other):
        return Jet(x + b for x, b in zip(self, other))

    def __sub__(self, other):
        return Jet(x - b for x, b in zip(self, other))

    def __rmul__(self, coeff):
        return Jet(coeff*x for x in self)

    def __neg__(self):
        return -1*self


zero = Jet([0]*6)


class Trace:
    def __init__(self):
        self.count = self.hits = 0

    def hinge(self, v):
        self.count += 1
        self.hits += (v[1] != 0) != (v[2] != 0)
        out = [max(0, x) for x in v]
        for i in (1, 2):
            if v[i] > 0:
                out[i+3] = v[i+3]
            if v[i] < 0:
                out[i+3] = 0
        return Jet(out)

    def retract(self, w, probe, extra):
        base, q = projection(w, probe), square(probe)
        total = -w[last]
        diff = {c: (2*a)*(w[c]-q[c]*total) for c in aux}
        offset = F(1, a)*(total-sum(diff.values(), zero))
        weights = {c: x+offset for c, x in diff.items()}
        low = offset
        for c in aux:
            if c != last:
                low = low-self.hinge(low-weights[c])
        cap = 2*self.hinge(low)
        new = {c: x-self.hinge(x)+self.hinge(x-cap) for c, x in weights.items()}
        raw = dict.fromkeys(coords, zero)
        total = sum(new.values(), zero)
        for c in aux:
            raw[c] = q[c]*total+F(1, 2*a)*(new[c]-new[last])
        resid = normal(raw, probe)
        amount = zero if extra is None else extra-self.hinge(extra-cap)
        p = penalty(True)
        return {c: base[c]+resid[c]+p[c]*amount for c in coords}


def trial(parent, u, probes, external):
    log = Trace()
    H = log.hinge
    dest = lifted(u, external)
    inp = dest if external else u
    w = {c: Jet([parent[c], probes[0][c], probes[1][c]]+[inp[c]]*3) for c in coords}
    alpha = -w[last]-w[0, z]
    ctrl = H(alpha)
    other = ctrl-alpha
    assert ctrl[1] > 0 == ctrl[2] and other[2] > 0 == other[1]
    assert ctrl[3:] == other[3:] == (0, 0, 0)
    extra = H(F(1, 3)*w[(2,)]) if external else None
    for probe in (0, 1):
        w = log.retract(w, probe, extra)
    assert all(row[1:3] == (0, 0) and row[3:] == (inp[c],)*3 for c, row in w.items())
    if not external:
        # The pinned change is after the two projections only.
        w = {c: Jet(row[:3]+(dest[c],)*3) for c, row in w.items()}
    assert all(row[3:] == (dest[c],)*3 for c, row in w.items())
    prehits = log.hits
    ref, p = reference(external), penalty(external)
    t = F(1, 3)*w[(2,)]
    tol = F(1, 16*D)*t
    dev = [w[c]-ref[c]*t for c in coords]
    d = H(t-16*sum((H(x-tol)+H(-x-tol) for x in dev), zero))
    small = {}
    for c in coords:
        cutoff = (F(4, 3) if p[c] else 4)*d
        small[c] = H(w[c]-cutoff)-H(-w[c]-cutoff)
    assert all(row[1:3] == (0, 0) for row in small.values())
    assert lifted({c: small[c][3] for c in ret}, external) == {c: small[c][3] for c in coords}
    # At the zero centers of the old copy all its comparisons are tied.
    old = Jet(support({c: row[k] for c, row in small.items()}) for k in range(6))
    fallback = old-(4*D)*d
    assert log.hits == prehits

    def controlled(v):
        before = log.hits
        value = H(H(v+ctrl)-ctrl+other)-other
        assert log.hits == before+2
        assert value == tuple(max(0, x) for x in v)
        return value

    def node(first, b, c, bottom, root=False):
        x = c+controlled(b-c)
        if root:
            x = fallback+controlled(x-fallback)
        f = x-first
        assert f[3] == f[4] == f[5]
        gap = f
        if bottom:
            dneg = controlled(-f)
            gap = f-2*dneg+H(dneg-ctrl)
            tail = max(-f[3], 0)
            assert gap[3:] == (f[3]-tail, f[3]-2*tail, f[3]-tail)
        assert gap[1:3] == (0, 0)
        assert max(0, gap[4]+gap[5]-gap[3]) == max(0, f[3])
        return first+H(gap)

    level = [w[(i,)]+w[(k,)]+w[i, k] for i, k in leaves]
    level = [node(*level[i:i+3], True) for i in range(0, len(level), 3)]
    while len(level) > 1:
        level = level[:-3]+[node(*level[-3:], False, len(level) == 3)]
    out, = level
    assert log.count == 6*a+4*D+3*r+3*j+4+3*int(external)
    assert log.hits == prehits+2*(r+1)+3*j
    assert out[0] == support(parent)
    assert out[3:] == (support(u),)*3
    return log.count, d[3] > 0


def inputs():
    rng = Random(923)
    wrong = dict.fromkeys(coords, 0)
    wrong[(0,)], wrong[(2,)] = 2, 3
    assert support(wrong) == 5
    assert support(projection(lifted(wrong, False), 1)) == 4
    assert support(projection(lifted(wrong, True), 1)) == 5
    for external in (False, True):
        changes = 0
        for step in range(36):
            parent = {c: rng.randrange(-5, 6) for c in coords}
            u = {c: rng.randrange(-5, 6) if c in ret else 0 for c in coords}
            if step % 3 == 0:
                parent = reference(external)
                u = {c: parent[c] if c in ret else 0 for c in coords}
                u[leaves[step//3]] += F(1, 64*D)
            probes = []
            for i in (0, 1):
                amount = F(1, 10**9) if step % 2 else 0
                pert = normal({c: amount*rng.randrange(-8, 9) for c in coords}, i)
                q = square(i)
                probes.append({c: q[c]+pert[c] for c in coords})
            if step % 3 == 1:
                parent = probes[(step//3) % 2]
            count, active = trial(parent, u, probes, external)
            changes += active
        print("external", external, "trials", step+1, "active", changes, "overhead", count)


def components():
    """Close arbitrary node sets by merging leaves, without a chosen dual basis."""
    layer = [set(range(k, k+3)) for k in range(0, len(leaves), 3)]
    tree = layer[:]
    while len(layer) > 1:
        tree.append(set.union(*layer[-3:]))
        layer = layer[:-3]+[tree[-1]]
    assert len(tree) == r
    for mask in range(1 << r):
        roots = [block for k, block in enumerate(tree) if (mask >> k) & 1]
        classes = [{k} for k in range(len(leaves))]
        for root in roots:
            touched = [c for c in classes if c & root]
            classes = [c for c in classes if not c & root]+[set.union(*touched)]
        closed = sum(any(s <= t for t in roots) for s in tree)
        assert len(leaves)-len(classes) == 2*closed >= 2*mask.bit_count()
    print("node subsets", 1 << r)


if __name__ == "__main__":
    inputs()
    components()
