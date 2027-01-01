"""Exact controls for the fixed facet review. Run with python3 -B."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def pairs(labels):
    return list(combinations(labels, 2))


def slope(r, s, t, V, edge):
    """Multiply the physical word coefficient by r(r-1)."""
    i, j = edge
    return (2 * t * (1 - s) + r * (s - t) * ((i in V) + (j in V))
            + r * (r - 1) * (i in V) * (j in V))


def restriction(r):
    """A genuine lift where unrestricted projection hits a forbidden face.

    All pure readings of y are at most zero. Every coordinate is at least
    -1. Split the lower slack on one exterior edge e into u + v + off.
    The last term is bounded above by the anchor slack.
    """
    labels = range(3 * r)
    E = pairs(labels)
    A = tuple(range(r))
    e = (r, r + 2)
    masks = {B: pairs(B) for B in combinations(labels, r)}
    rest = [f for f in E if f != e]
    # Mode 01 at this matching transversal marks the lower facet.
    V = {0} | set(range(r, 3 * r, 2))
    assert sum(slope(r, 0, 1, V, f) for f in pairs(A)) == 0
    assert slope(r, 0, 1, V, e) == (r - 1) * (r - 2) > 0

    def lift(y, u, v, off, ray, free):
        # The unused free coordinate gives lineality.
        assert u + v + off == 1 + y[e]
        sl = {B: -sum(y[f] for f in es) for B, es in masks.items()}
        sl.update({f: 1 + y[f] for f in rest})
        sl.update(u=u, v=v, off=off, cap=sl[A] - off, du=2 * u, dv=3 * v, ray=ray)
        assert all(x >= 0 for x in sl.values())
        return sl

    def positive(sl):
        return {i for i, x in sl.items() if x > 0}

    # This point makes all possible rows live simultaneously.
    inside = set(pairs(A))
    face = {f: 0 if f in inside else -F(1, 2) for f in E}
    live_point = lift(face, F(1, 4), F(1, 4), 0, 1, -10)
    L = positive(live_point)
    assert set(live_point) - L == {A, "off", "cap"}
    ridge = dict(face)
    ridge[e] = -1
    assert {B for B, es in masks.items() if sum(ridge[f] for f in es) == 0} == {A}
    assert {f for f in E if ridge[f] == -1} == {e}

    # An off-face point pays the entire selected lower slack via off.
    other = lift({f: -F(1, 2) for f in E}, 0, 0, F(1, 2), 0, 100)
    X = positive(other)
    count = 0
    for u, ray in product([F(0), F(1, 3), F(1)], [0, 2 ** 40]):
        base = lift(dict.fromkeys(E, 0), u, 1 - u, 0, ray, 1)
        assert base == lift(dict.fromkeys(E, 0), u, 1 - u, 0, ray, -(2 ** 50))
        J = positive(base)
        assert J <= L and set(rest) <= J & X
        for a, b in product([F(0), F(1, 5), F(1)], repeat=2):
            cert = dict(u=a, du=(1 - a) / 2, v=b, dv=(1 - b) / 3, off=F(1))
            I = positive(cert)
            for sl, target in [(base, 1), (other, F(1, 2)), (live_point, F(1, 2))]:
                assert sum(cert[i] * sl[i] for i in cert) == target
            assert I & J and I & X == {"off"}
            assert not I & L & X
            # The full segment hits every required support. The slice is
            # the first endpoint. Projecting both endpoints would fail.
            for t in [F(0), F(1, 7), F(1)]:
                x = {i: (1 - t) * (i in J) + t * (i in X) for i in base}
                assert sum(x[i] for i in I) >= 1 and all(x[f] == 1 for f in rest)
                assert (x["off"] == 0) == (t == 0)
            d = min(base[i] for i in J)
            M = max(base.values())
            assert all(d * (i in J) <= base[i] <= M * (i in J) for i in base)
            count += 1
    return count


def restriction_map(r):
    """Check the linear map on every physical coordinate of the smaller words."""
    m = (r - 2) // 3
    k = 3 * m
    assert k + 2 <= r and m >= 2
    # Reverse the order of the matching, and reverse alternate pairs.
    bank = [(i, i + 1) for i in range(r, 3 * r, 2)][::-1]
    bank = [b[::-1] if i % 2 else b for i, b in enumerate(bank)]
    data = [b[0] for b in bank[:k]]
    pin = r - 1
    fixed = list(range(r - m - 2)) + [bank[k][0], bank[k + 1][0]]
    assert pin not in fixed and len(set(fixed)) == r - m
    E = pairs(range(k))
    lr, lm = r * (r - 1), m * (m - 1)

    def project(y):
        # y is a symmetric pair reading. Return lm times its projection.
        c = sum(y(f) for f in pairs(fixed))
        lin = [sum(y((i, j)) for j in fixed) for i in data]
        return {(i, j): 2 * c + m * (lin[i] + lin[j]) + lm * y((data[i], data[j]))
                for i, j in E}

    def embedded(s, t, V):
        first = V | ({k} if s else set()) | ({k + 1} if not t else set())
        return {pin} | {b[0 if i in first else 1] for i, b in enumerate(bank)}

    probes = range(1 << k) if m <= 3 else [0, 1, 2, 5, (1 << k) - 1, (1 << k) // 3]
    columns = 0
    for s, t, bits in product(range(2), range(2), probes):
        V = {i for i in range(k) if (bits >> i) & 1}
        W = embedded(s, t, V)
        assert W & set(range(r)) == {pin} and len(W) == r + 1
        q = project(lambda f: slope(r, 0, 1, W, f))
        assert all(q[e] == lr * slope(m, s, t, V, e) for e in E)
        columns += 1

    # Read a nonconstant affine segment on the facet hyperplane.
    def y(f):
        i, j = sorted(f)
        return 0 if j < r else (11 * i - 5 * j + i * j) % 17 - 8

    def z(f):
        return y(f) + int(set(f) == {fixed[-1], data[0]}) - int(set(f) == {fixed[-1], data[1]})

    def lift_mask(B):
        return fixed + [data[i] for i in B]

    projected = [project(f) for f in (y, z)]
    for B in combinations(range(k), m):
        for f, q in zip([y, z], projected):
            assert lm * sum(f(e) for e in pairs(lift_mask(B))) == sum(q[e] for e in pairs(B))

    # One physical point per translated column is fixed before mixing.
    # Both endpoints lose somewhere, and both win at the middle mixture.
    masks = [[i] + list(range(2, m + 1)) for i in (0, 1)]
    big = [pairs(lift_mask(B)) for B in masks]
    small = [pairs(B) for B in masks]
    mixtures = [F(0), F(1, 7), F(1, 2), F(4, 5), F(1)]
    scale = 7
    fixed_columns = []
    for s, t, V in product(range(2), range(2), [set(), {0}, {1}, {0, 1}, set(range(k))]):
        W = embedded(s, t, V)
        for i, f in enumerate([y, z]):
            physical = [sum(scale * lr * f(e) - slope(r, 0, 1, W, e) for e in B)
                        for B in big]
            smaller = [sum(slope(m, s, t, V, e) for e in B) for B in small]
            fixed_columns.append((i, physical, smaller))
    seen = set()
    checks = 0
    for tweight in mixtures:
        def mix(vals):
            return tweight * vals[0] + (1 - tweight) * vals[1]

        raw = [mix([sum(f(e) for e in B) for B in big]) for f in (y, z)]
        images = [scale * mix([sum(q[e] for e in B) for B in small]) / lm for q in projected]
        assert images == [scale * v for v in raw]
        seen.add(tuple(i for i in range(2) if images[i] == max(images)))
        for i, physical, smaller in fixed_columns:
            loss = mix(smaller) / lm
            slack = scale * max(raw) - mix(physical) / lr
            assert slack == loss + max(images) - images[i] >= 0
            checks += 1
    assert seen == {(0,), (0, 1), (1,)}
    return columns, columns * len(E), 2 * comb(k, m), checks


if __name__ == "__main__":
    print("Face restriction tests", sum(restriction(r) for r in (3, 4, 5)))
    cases = [restriction_map(r) for r in range(8, 17)]
    print("Matched words, entries, endpoint readings, mixed slacks",
          tuple(map(sum, zip(*cases))))
