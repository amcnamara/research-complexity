"""Independent controls for the block price statement. Run with python3 -B."""

from collections import Counter
from itertools import product


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def choices(k):
    # The constant here is the coefficient of D, so this checks all scales.
    for x, *y in product((0, 1), repeat=k + 1):
        yield x, tuple(y), -sum(abs(x - bit) for bit in y)


def cycle_test(k):
    """Enumerate the doubled cycle and the uniquely matched padding path."""
    side = 2 * k + 4
    adj = [[] for _ in range(side)]
    # Each tuple gives a right endpoint, a label, a constant and a price index.
    for j in range(k):
        for x, y in product((0, 1), repeat=2):
            adj[j].append(((j + x) % k, (x, y), -abs(x - y), j if y else None))
    for j in range(k, side):
        for dest in range(j, min(j + 2, side)):
            adj[j].append((dest, None, 0, None))
    assert 2 * side == 4 * k + 8 and sum(map(len, adj)) == 6 * k + 7

    def visit(used, selected):
        j = len(selected)
        if j == side:
            yield selected
            return
        for dest, *data in adj[j]:
            if dest not in used:
                yield from visit(used | {dest}, selected + [data])

    actual = Counter()
    for matching in visit(set(), []):
        labels = [lab for lab, _, _ in matching if lab is not None]
        (x,) = {a for a, _ in labels}
        y = tuple(bit for _, bit in labels)
        slopes = Counter(c for _, _, c in matching if c is not None)
        assert tuple(slopes[j] for j in range(k)) == y
        actual[x, y, sum(b for _, b, _ in matching)] += 1
    assert actual == Counter(choices(k))
    return actual.total()


def rank_test():
    """A two-dimensional family of changes wins every sign in three blocks."""
    signs = list(product((-1, 1), repeat=3))
    normal = (1, 2, 4)
    factors = (11, 5, 5, 6)
    r, q = {}, {}
    for s, scale in zip(signs[:4], factors, strict=True):
        v = tuple(scale * (21 * a - dot(s, normal) * b)
                  for a, b in zip(s, normal, strict=True))
        r[s] = v
        r[tuple(-a for a in s)] = tuple(-a for a in v)
    for s in signs:
        assert dot(normal, r[s]) == 0
        q[s] = tuple(v - int(a == 1) for a, v in zip(s, r[s], strict=True))
    # Antipodality gives twice these independent vectors as differences.
    a, b = r[signs[0]], r[signs[1]]
    assert a[0] * b[1] != b[0] * a[1]
    margin = min(dot(s, q[s]) - dot(s, q[t]) for s in signs for t in signs if s != t)
    assert margin == 1
    # D = 2, prices (sign, 0, 0) per block. Test the actual objective.
    for s in signs:
        base = 0
        for bit in s:
            rows = [(bit * y[0] + 2 * c, x, y) for x, y, c in choices(3)]
            top = max(rows)[0]
            u = int(bit == 1)
            assert [(x, y) for val, x, y in rows if val == top] == [(u, (u,) * 3)]
            base += top
        target = base + max(dot(s, corner) for corner in q.values())
        assert target == max(dot(s, leaf) for leaf in r.values()) == dot(s, r[s])
    return len(signs), margin


def switch_test():
    """One parallel cycle and two paths. Net change hides all tangent motion."""
    zero = (0, 0, 0)
    units = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    # Require 0,1,2 covered and 7 uncovered. Edge 5 touches a forbidden vertex.
    edges = [(0, 1), (0, 1), (2, 3), (2, 4), (5, 6), (4, 7)]
    constants = (-11, 19, 3, -2, -8, 70)
    vertices = {3: units[1], 5: units[2], 2: (11, 12, 13)}
    offset = (7, -3, 1)

    def score(matching, p):
        covered = [v for e in matching for v in edges[e]]
        assert len(covered) == len(set(covered))
        assert {0, 1, 2} <= set(covered) and 7 not in covered
        return (dot(offset, p) + sum(constants[e] for e in matching)
                + sum(dot(vertices.get(v, zero), p) for v in covered)
                + (p[0] if 0 in matching else 0))

    def switch(bits):
        return [bits[0], 2 + bits[1]] + ([] if bits[2] else [4])

    c = (10, -3, -7)
    m, n = switch((0, 0, 0)), switch((1, 1, 1))
    baseline = score(m, c) + score(n, c)
    for d in [(-1, 1, 0), (-1, 0, 1)]:
        plus = tuple(a + b for a, b in zip(c, d, strict=True))
        minus = tuple(a - b for a, b in zip(c, d, strict=True))
        assert score(m, plus) + score(n, minus) == baseline
        values = []
        for bits in product((0, 1), repeat=3):
            u, v = switch(bits), switch(tuple(1 - b for b in bits))
            assert score(u, c) + score(v, c) == baseline
            values.append(score(u, plus) + score(v, minus) - baseline)
        assert max(values) == sum(abs(dot(d, e)) for e in units) == 2


def parallel_test():
    """Adverse reading where only edges used in one matching count."""
    k = 9
    edges = list(choices(k))  # Each is a separate edge on the forced pair.
    assert len(edges) == 1024
    assert sum(any(y) for _, y, _ in edges) == 1022
    assert (2 * 2 + 1) ** 2 * 3 ** 1 == 75 < 2 ** (k - 1) == 256


if __name__ == "__main__":
    assert __debug__, "Enable assertions"
    print("Perfect matchings by k", {k: cycle_test(k) for k in (3, 5, 7, 9)})
    print("Rank two, number of winning signs and minimum margin", rank_test())
    switch_test()
    print("Tangent gains before and after switching", 0, 2)
    parallel_test()
    print("Per-matching interpretation fails with B = 75 and M = 256")
