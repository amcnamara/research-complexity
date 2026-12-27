"""Finite tests for layout.md and grid.md. The source maps here are controls."""
from fractions import Fraction
from itertools import product
from math import isqrt
from random import Random


def increments(n, coeff):
    a, b, c, d = coeff
    i = j = 0
    h, dx, dy = b * n * n, n * a, -d * n
    pairs = []
    turns = 0
    while i < n and j < n:
        assert h == n * (a * i + b * n) - j * (c * i + d * n)
        assert (dx, dy) == (n * a - c * j, -c * i - d * n)
        if h + dx <= 0:
            x, y = 1, 0
        elif h + dy >= 0:
            x, y = 0, 1
        else:
            pairs.append((i, j))
            corner = h + dx + dy - c
            x, y = int(corner <= 0), int(corner >= 0)
        h += x * dx + y * dy - c * x * y
        dx -= c * y
        dy -= c * x
        i += x
        j += y
        turns += 1
    assert turns <= 2 * n
    return pairs


def reference(n, coeff):
    a, b, c, d = coeff
    image = [Fraction(a * i + b * n, c * i + d * n) for i in range(n + 1)]
    # Direct interval intersection, including clipping and ties.
    cuts = [Fraction(i, n) for i in range(n + 1)]
    return [(i, j) for i in range(n) for j in range(n)
            if max(image[i], cuts[j]) < min(image[i + 1], cuts[j + 1])]


def layers(n, coeffs):
    ans = []
    for coeff in coeffs:
        pairs = increments(n, coeff)
        assert pairs == reference(n, coeff)
        for color in range(4):
            layer = pairs[color::4]
            for b in range(2):
                seq = [e[b] for e in layer]
                assert seq == sorted(set(seq))
            ans.append(layer)
    return ans


def complete(n, layers):
    rows = []
    for layer in layers:
        done = [sorted(set(range(n)) - {e[b] for e in layer}) for b in range(2)]
        row = layer + list(zip(*done))
        assert len(row) == n
        rows += row
    return rows


def endpoint_order(n, layers, b):
    order = []
    # Only the one-sided masks are read in these two sweeps.
    for layer in layers:
        mask = [False] * n
        for pair in layer:
            assert not mask[pair[b]]
            mask[pair[b]] = True
        for marked in (True, False):
            for j in range(n):
                if mask[j] == marked:
                    order.append(j)
    return order


def targets(n, layers, b):
    slots = complete(n, layers)
    at = {(v // n, e[b]): v for v, e in enumerate(slots)}
    assert len(at) == len(slots)
    return [at[((v // n + 1) % len(layers), e[b])] for v, e in enumerate(slots)]


def route(n, layers, b):
    d, p = len(layers), len(layers) * n
    seq = endpoint_order(n, layers, b)
    assert seq == [e[b] for e in complete(n, layers)]
    physical = [j for j in seq for _ in range(3)] + seq
    lengths = sum(abs(x - y) for x, y in zip(physical, physical[1:]))
    assert lengths <= 8 * p + n and all(physical.count(j) == 4 * d for j in range(n))
    # Label each field by its source bit address, then read in final-array order.
    cells = [[None] * d for _ in range(n)]
    for v, j in enumerate(seq):
        k = (v // n + 1) % d
        assert cells[j][k] is None
        cells[j][k] = v
    reads = [cells[j][v // n] for v, j in enumerate(seq)]
    dest = targets(n, layers, b)
    assert sorted(dest) == list(range(p))
    assert all(reads[dest[v]] == v and seq[dest[v]] == seq[v] for v in range(p))
    return reads, dest


def masks():
    coeffs = [(1, 0, 0, 1), (8, 1, 0, 8), (8, -1, 0, 8),
              (8, 0, 1, 8), (8, 0, -1, 8), (5, -1, 1, 5), (6, 1, -1, 6)]
    rng = Random(20261227)
    count = 0
    for n in [*range(1, 45), 63, 64, 65, 127, 128]:
        src = layers(n, coeffs)
        p = n * len(src)
        for b in range(2):
            reads, dest = route(n, src, b)
            y = [rng.randrange(2) for _ in range(p)]
            z = [y[dest[i]] for i in range(p)]
            assert [z[i] for i in reads] == y
            z[rng.randrange(p)] ^= 1
            assert [z[i] for i in reads] != y
            count += 1
    print("mask families", count // 2, "interval lists", count // 2 * len(coeffs),
          "two-sweep orders", count)


def shifted(n, d):
    return [[(i, i + a) for i in range(n - a)] for a in range(d)]


def expansion():
    total = 0
    for n in range(2, 6):
        d = 3
        src = shifted(n, d)
        pairs = complete(n, src)
        # Finite source slack. No asymptotic claim on the cyclic shifts.
        slack = min(Fraction(len({j for i, j in pairs if (x >> i) & 1}), x.bit_count()) - 1
                    for x in range(1, 1 << n) if 2 * x.bit_count() <= n)
        assert slack > 0
        pi = [route(n, src, b)[1] for b in range(2)]
        for mask in range(1, 1 << (d * n)):
            size = mask.bit_count()
            if 2 * size > d * n:
                continue
            outgoing = sum(((mask >> i) & 1) and not ((mask >> j) & 1)
                           for perm in pi for i, j in enumerate(perm))
            assert outgoing * d * (1 + slack) >= size * slack
            total += 1
    print("slot subset checks", total)


def raw():
    # A two-layer small case tests every binary label and every data word.
    n = d = 2
    p = n * d
    src = shifted(n, d)
    reads, pi = zip(*(route(n, src, b) for b in range(2)))
    both = 0
    yes = [0, 0]
    mincut = 4 * p
    for bits in product(range(2), repeat=4 * p):
        y = bits[3 * p:]
        base = bits[:3 * p:3]
        shared = sum(x != y[i] for i, x in enumerate(base))
        path = sum(x != y0 for x, y0 in zip(bits, bits[1:]))
        cuts, accepts = [], []
        # With bits read as tile labels, split a majority tile at the stream cut.
        heavy = next((v for v in (0, 1) if 2 * base.count(v) > p), None)
        after = [2 if a == heavy else a for a in y]
        hits = []
        arc_changes = 0
        for b in (0, 1):
            z = bits[1 + b:3 * p:3]
            # A target with two different-label ports still counts just once.
            hits.append(sum(after[j] != base[j] or after[j] != z[reads[b][j]]
                            for j in range(p)))
            count = shared + sum(z[i] != y[j] for i, j in enumerate(pi[b]))
            parity = sum((base[j] + z[reads[b][j]]) * y[j] for j in range(p)) % 2
            assert parity == sum(base[i] * y[i] + z[i] * y[pi[b][i]] for i in range(p)) % 2
            ok = all(y[j] == base[j] == z[reads[b][j]] for j in range(p))
            assert ok == (count == 0)
            cuts.append(count)
            accepts.append(ok)
            yes[b] += ok
            arc_changes += sum(base[i] != base[j] for i, j in enumerate(pi[b]))
        both += all(accepts)
        bad = sum(len(set(bits[3 * i:3 * i + 3])) > 1 for i in range(p))
        assert arc_changes <= 2 * bad + sum(cuts)
        assert arc_changes <= 2 * bad + sum(hits)
        if heavy is None:
            # At n=d=2 the completed source has slack 1, so h=1/4.
            assert p <= 4 * arc_changes
        else:
            assert 2 * min(hits) > p
        assert p <= 8 * (sum(hits) + bad)
        if sum(bits) == 2 * p:
            mincut = min(mincut, path + sum(cuts) - shared)
    assert yes == [2**(2*p)] * 2 and both == 2**p and mincut > 0
    print("raw labelings", 2**(4*p), "selector counts", yes, "both", both, "bisection", mincut)


def grid():
    good = 0
    for k in range(16, 129):
        r, t = isqrt(k - 1) + 1, isqrt(k) // 4
        rows = 0
        for a in range(k):
            s = 2 * a % k
            residues = {(i + j * s) % k for i in range(t) for j in range(t)}
            rows += len(residues) == t * t
            j = next(i for i in range(1, r + 1)
                     if min(i * s % k, -i * s % k) * r <= k)
            order = sorted(range(k), key=lambda c: j*c % k)
            rank = dict(zip(order, range(k)))
            for step in (1, s, s + 1):
                cost = sum(abs(rank[c] - rank[(c + step) % k]) for c in range(k))
                assert cost <= 6 * k * r
        assert rows >= k - 4*t*t
        good += rows
    print("grid sides 16..128, rows with distinct box displacements", good)


if __name__ == "__main__":
    masks()
    expansion()
    raw()
    grid()
