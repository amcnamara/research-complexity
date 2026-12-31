"""Exact finite checks for the pinned transfer note. No graph instances or solvers."""

from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from subprocess import check_output

REVISION = "235c0a28b5758bd3e0cb4f40f2bb7885599692ee"
SOURCE = "programs/geometric-complexity/sprints/parity-of-optimization/TRANSFER.md"
DIGEST = "6a2155137005c94f6ad7012e19a14547a82abc04849eb1d78ff369c3b9007c1c"


def check_source():
    note = check_output(["git", "show", f"{REVISION}:{SOURCE}"], cwd=Path(__file__).parent)
    assert sha256(note).hexdigest() == DIGEST
    print("pinned SHA-256", DIGEST)


def local_checks():
    wires = 0
    for a, b, c, e in product(range(-3, 4), repeat=4):
        assert (a + c) - (b + e) == (a - b) + (c - e)
        assert (a + e) - (b + c) == (a - b) - (c - e)
        assert max(a + e, c + b) - (b + e) == max(a - b, c - e)
        assert (a + b) % 2 == (a - b) % 2
        wires += 1
    # A maximum on residues loses order, even at a signed unit price.
    assert max(-1, 0) % 2 != max((-1) % 2, 0)
    triples = 0
    for y, z, t in product((0, 1), range(-6, 7), range(7)):
        score = y - z*z - t
        assert score <= 1
        assert (score == 1) == (y == 1 and z == 0 and t == 0)
        triples += 1
    print("wire quadruples", wires, "scalar penalty triples", triples)


def segment_controls():
    # The only price exposing the full unit segment is zero.
    for w in range(-7, 8):
        unit, triple = max(0, w), max(0, 3*w)
        assert (unit - triple) % 2 == 0
        assert triple == unit + 2*max(0, w)
    # Reversing the roles preserves parity but breaks subadditivity.
    def twice_residual(w):
        return max(0, w) - max(0, 3*w)

    assert twice_residual(0) > twice_residual(-1) + twice_residual(1)
    print("unit and nonunit segment controls passed")


def tetrahedron():
    # Fixed three-dimensional fixture. Two of the eight candidate sums
    # are interior points of the edge from (0,0,0) to (3,0,0).
    target = {(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 1)}
    body = {(0, 0, 0), (3, 0, 0), (0, 1, 0), (2, 1, 0), (1, 1, 1), (3, 1, 1)}
    sums = {(x + offset, y, z) for x, y, z in target for offset in (0, 2)}
    assert body < sums and sums - body == {(1, 0, 0), (2, 0, 0)}
    label = {v: tuple(x % 2 for x in v) for v in body}
    assert set(label.values()) == target
    halves = {v: tuple(x // 2 for x in v) for v in body}
    assert set(halves.values()) == {(0, 0, 0), (1, 0, 0)}

    def dot(w, v):
        return sum(a*b for a, b in zip(w, v, strict=True))

    def exposed(vertices, w):
        values = {v: dot(w, v) for v in vertices}
        height = max(values.values())
        return height, {v for v in vertices if values[v] == height}

    grid = list(product(range(-3, 4), repeat=3))
    edges = set()
    probes = 0
    for w in grid:
        p, vs = exposed(body, w)
        c, xs = exposed(target, w)
        assert p % 2 == c % 2
        assert {label[v] for v in vs} == xs
        assert p - c == 2 * max(dot(w, q) for q in halves.values())
        if len(vs) == 2:
            edges.add(tuple(sorted(vs)))
        if len(vs) == 1:
            v, = vs
            # A strict gap is at least one and a unit shift costs at most three.
            for i in range(3):
                shift = tuple(4*a + (i == j) for j, a in enumerate(w))
                ps, vs1 = exposed(body, shift)
                cs, xs1 = exposed(target, shift)
                assert vs1 == vs and xs1 == xs and ps % 2 == cs % 2
                assert (ps - 4*p) % 2 == (cs - 4*c) % 2 == v[i] % 2
                probes += 1
    # Identify edges by actual two-vertex exposed faces, independently of labels.
    lengths = []
    for a, b in edges:
        step = tuple(t - s for s, t in zip(a, b, strict=True))
        d = tuple(t - s for s, t in zip(label[a], label[b], strict=True))
        length = max(map(abs, step))
        if any(d):
            assert length % 2 == 1 and step == tuple(length*i for i in d)
        else:
            assert length % 2 == 0
        lengths.append(length)
    assert sorted(lengths) == [1]*6 + [2, 2, 3]
    for w in grid:
        _, winners = exposed(body, w)
        for v in body - winners:
            higher = {u for u in body if tuple(sorted((u, v))) in edges and dot(w, u) > dot(w, v)}
            assert higher and all(dot(w, halves[u]) >= dot(w, halves[v]) for u in higher)
    print("tetrahedron prices", len(grid), "shifted probes", probes, "lengths", sorted(lengths))


def interval_checks():
    spans = list(combinations_with_replacement(range(-4, 5), 2))
    split = overlap = nested = 0
    for (a, b), (c, d) in product(spans, repeat=2):
        u, v = b - a, d - c
        assert (b + d) - (a + c) == u + v
        if (u + v) % 2:
            assert (u % 2) != (v % 2)
        if (a, b) == (c, d):
            assert (u + v) % 2 == 0
        if u % 2 or v % 2:
            continue
        width = max(b, d) - min(a, c)
        if a <= c <= d <= b or c <= a <= b <= d:
            assert width % 2 == 0
            nested += 1
        if width % 2:
            assert (a < c and b < d) or (c < a and d < b)
            assert all((x - y) % 2 for x in (a, b) for y in (c, d))
            split += 1
            overlap += max(a, c) < min(b, d)
    assert split > overlap > 0 and nested > 0
    print("interval pairs", len(spans)**2, "even nested", nested, "odd split", split,
          "of which overlapping", overlap)


def binary_faces():
    pair_count = word_checks = 0
    for n in range(1, 7):
        words = list(product((0, 1), repeat=n))
        pairs = list(combinations(range(n), 2))
        lifted = {x: x + tuple(x[i]*x[j] for i, j in pairs) for x in words}
        seen = set()
        for x, y in combinations(words, 2):
            d = tuple(b - a for a, b in zip(lifted[x], lifted[y], strict=True))
            sig = tuple(t % 2 for t in d)
            assert any(sig[:n]) and sig not in seen
            seen.add(sig)
            pair_count += 1
            # Expand the pinned product of distances and check every word.
            sx, sy = sum(x), sum(y)
            a, b = [tuple(1 - 2*t for t in word) for word in (x, y)]
            linear = tuple(sx*b[i] + sy*a[i] + a[i]*b[i] for i in range(n))
            quadratic = tuple(a[i]*b[j] + a[j]*b[i] for i, j in pairs)
            terms = linear + quadratic
            for z, p in lifted.items():
                hx = sum(z[i] != x[i] for i in range(n))
                hy = sum(z[i] != y[i] for i in range(n))
                value = -sx*sy - sum(c*t for c, t in zip(terms, p, strict=True))
                assert value == -hx*hy
                assert (value == 0) == (z in (x, y))
                word_checks += 1
    # The two different diagonals of the square collide on singles alone.
    assert (0 ^ 3) == (1 ^ 2)
    print("distinct pairs across lengths 1 to 6", pair_count, "distance tests", word_checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O so assertions are active")
    check_source()
    local_checks()
    segment_controls()
    tetrahedron()
    interval_checks()
    binary_faces()
