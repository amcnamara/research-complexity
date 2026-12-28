"""Finite controls for images.md. K5 is a test graph, not a large split host."""

from fractions import Fraction
from itertools import combinations
from math import prod
from random import Random


def span_rank(vectors):
    pivots = {}
    for x in vectors:
        while x:
            k = x.bit_length()
            if k not in pivots:
                pivots[k] = x
                break
            x ^= pivots[k]
    return len(pivots)


def bits(mask):
    while mask:
        low = mask & -mask
        yield low
        mask -= low


def dot(x, y):
    return (x & y).bit_count() % 2


def main():
    v = 5
    edges = list(combinations(range(v), 2))
    m = len(edges)
    d = v + m
    all_edges = (1 << m) - 1
    tau = (1 << v) - 1
    inc = [sum(1 << i for i, e in enumerate(edges) if w in e) for w in range(v)]
    ports = [
        1 << w | a << v
        for w in range(v)
        for a in range(1 << m)
        if not a & ~inc[w]
    ]
    assert len(ports) == 16 * v
    assert span_rank(ports) == d
    connected = [s for s in range(1 << m) if span_rank(x & s for x in inc) == v - 1]
    trees = [s for s in connected if s.bit_count() == v - 1]
    assert len(trees) == v ** (v - 2)
    freq = [sum(t & ~s == 0 for t in trees) for s in connected]
    mass = len(trees) * (1 << (m - v + 1))
    assert sum(freq) == mass
    marginal = {
        i: Fraction(sum(bool(t & i) for t in trees), len(trees)) for i in bits(all_edges)
    }
    # Verify the determinant moment bound for every possible edge pivot set.
    for piv in range(1 << m):
        actual = Fraction(sum(2 ** (t & piv).bit_count() for t in trees), len(trees))
        assert actual <= prod(1 + marginal[i] for i in bits(piv))
    # A unit outside a connected support breaks the only dependence,
    # regardless of the other coefficients of the replacement equation.
    swaps = 0
    for s in connected:
        for w in range(v):
            rest = [x & s for i, x in enumerate(inc) if i != w]
            assert span_rank(rest) == v - 1
            for a in range(1 << m):
                if a & ~inc[w] == 0 and a & ~s:
                    assert span_rank([*rest, a]) == v
                    swaps += 1
    normals = []
    for s, weight in zip(connected, freq):
        for b in range(1 << v):
            if b.bit_count() % 2:
                f = b | s << v
                allowed = [x for x in ports if not dot(f, x)]
                assert len(allowed) == 8 * v and span_rank(allowed) == d - 1
                assert span_rank([*allowed, tau]) == d
                normals.append((f, weight))
    # Check non-coordinate subspaces by exact averaging over all normals.
    rng = Random(176)
    alpha = (1 + max(marginal.values())) / 2
    trials = 0
    for t in range(1, d):
        for _ in range(12):
            kernel = []
            while len(kernel) < t:
                z = rng.randrange(1 << d)
                if span_rank([tau, *kernel, z]) == len(kernel) + 2:
                    kernel.append(z)
            power = sum(w for f, w in normals if all(not dot(f, x) for x in kernel))
            assert Fraction(power, mass << (v - 1)) <= alpha**t
            # Test the matched kernel on the original columns and on the
            # target, then switch one shift to recover full image.
            f, _ = rng.choice(normals)
            matched = [x ^ tau if dot(f, x) else x for x in kernel]
            cols = [x for x in ports if not dot(f, x)]
            assert span_rank([*cols, *matched]) == d - 1
            matched[0] ^= tau
            assert span_rank([*cols, *matched]) == d
            trials += 1
    print(f"{len(trees)} trees, {1<<m} pivot sets, {swaps} swaps, "
          f"{len(normals)} normals, {trials} kernels, bound base {alpha}")


if __name__ == "__main__":
    main()
