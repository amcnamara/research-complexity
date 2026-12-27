"""Exact finite checks of the addressed coefficient bound. No formula search."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def cut(vertices, edges):
    return sum(1 << i for i, (u, v) in enumerate(edges)
               if (vertices >> u ^ vertices >> v) & 1)


def components(n, edges, removed):
    parts = [{v} for v in range(n)]
    for i, (u, v) in enumerate(edges):
        if removed >> i & 1:
            continue
        a, b = (next(p for p in parts if w in p) for w in (u, v))
        if a is not b:
            a.update(b)
            parts.remove(b)
    return [len(p) for p in parts]


def compatible_terms(addresses, n, edges):
    """Data patterns of all terms whose address literals hold, with multiplicity."""
    rows = [() for a, b in combinations(addresses, 2) if a == b]
    for v in range(n):
        names = [a for a, e in zip(addresses, edges) if v in e]
        if len(names) == len(set(names)):
            for bits in product(range(2), repeat=len(names)):
                if sum(bits) % 2 != (v == 0):
                    rows.append(tuple(zip(names, bits)))
    return rows


def pairings(indices):
    if not indices:
        yield ()
        return
    for b in indices[1:]:
        pair = (1 << indices[0]) | (1 << b)
        rest = [i for i in indices[1:] if i != b]
        for tail in pairings(rest):
            yield (pair,) + tail


def audit_graph(name, n, edges):
    m = len(edges)
    pool = 1 << (2 * m * m - 1).bit_length()
    addresses = [((pool - 1) + i * 37) % pool for i in range(m)]
    assert len(set(addresses)) == m
    stars = [cut(1 << v, edges) for v in range(n)]
    all_cuts = [cut(u, edges) for u in range(1 << n)]
    h = min(Fraction(d.bit_count(), u.bit_count())
            for u, d in enumerate(all_cuts) if 0 < 2 * u.bit_count() <= n)
    assert min(d.bit_count() for d in all_cuts[1:-1]) >= 3
    assert h * n > 2 * max(d.bit_count() for d in stars)
    words = range(1 << m)
    defects = [sum(1 << v for v, d in enumerate(stars)
                   if (z & d).bit_count() % 2 != (v == 0)) for z in words]
    counts = [bad.bit_count() for bad in defects]
    assert min(counts) == 1 and all(c % 2 for c in counts)
    rows = compatible_terms(addresses, n, edges)
    collided = addresses.copy()
    collided[1] = collided[0]
    other = compatible_terms(collided, n, edges)
    assert other.count(()) == 1

    def count(terms, locs, z):
        data = {a: (z >> i) & 1 for i, a in enumerate(locs)}
        return sum(all(data[a] == b for a, b in row) for row in terms)

    assert [count(rows, addresses, z) for z in words] == counts
    changes = sum(count(other, collided, z) != counts[z] for z in words)
    assert changes > 0

    # For each split find crossing incident edges and a baseline with one
    # defect away from their endpoints. Test the same minor at two shifts.
    splits = 0
    for side in range(1, 1 << m, 2):
        if side == (1 << m) - 1:
            continue
        i, j = next((i, j) for i, j in combinations(range(m), 2)
                    if (side >> i ^ side >> j) & 1 and set(edges[i]) & set(edges[j]))
        q = next(iter(set(range(n)) - set(edges[i]) - set(edges[j])))
        z = defects.index(1 << q)
        minor = [counts[z ^ (a << i) ^ (b << j)] for a, b in product(range(2), repeat=2)]
        assert minor == [1, 3, 3, 3]
        for den in (1, 8):
            a, b, c, d = [den * t - 1 for t in minor]
            assert a * d - b * c == -2 * den * (3 * den - 1)
        splits += 1

    # A different signed functional from the truncated one. Use all cuts
    # once, choosing a smallest shore and breaking ties by integer order.
    chosen = [u for u in range(1 << n)
              if (u.bit_count(), u) < (n - u.bit_count(), (1 << n) - 1 - u)]
    weights = [sum((-1) ** ((u & 1) + (z & all_cuts[u]).bit_count())
                   for u in chosen) for z in words]
    assert sum(weights) == 1 << m
    assert sum(w * c for w, c in zip(weights, counts)) == 0
    cylinders, negative, low = 0, 0, 0
    for scope in words:
        sizes = components(n, edges, scope)
        marginal = Counter()
        for z in words:
            marginal[z & scope] += weights[z]
        assert len(marginal) == 1 << scope.bit_count()
        if 2 * max(sizes) > n:
            assert min(marginal.values()) >= 0
        else:
            assert 2 * scope.bit_count() >= h * n
            assert 3 * len(sizes) <= 2 * scope.bit_count()
            assert max(map(abs, marginal.values())) <= 1 << (m - scope.bit_count() + len(sizes) - 1)
        cylinders += len(marginal)
        negative += sum(w < 0 for w in marginal.values())
        low = min(low, min(marginal.values()))
    assert cylinders == 3 ** m
    print(name, "h", h, "N", pool, "counts", dict(Counter(counts)),
          "changed after collision", changes, "splits", splits,
          "cylinders", cylinders, "negative", negative, "min", Fraction(low, 1 << m))

    # Parity tables on disjoint pairs are products of short sums of monomials.
    # For odd m leave the last bit free.
    minimum = 0
    for pairs in pairings(list(range(m - m % 2))):
        mass = Counter()
        for z in words:
            mass[tuple((z & p).bit_count() % 2 for p in pairs)] += weights[z]
        minimum = min(minimum, min(mass.values()))
    print("minimum functional on products of pair parities", Fraction(minimum, 1 << m))


def partitions(total, cap):
    if not total:
        yield ()
    for size in range(min(total, cap), 0, -1):
        for rest in partitions(total - size, size):
            yield (size,) + rest


def profile(blocks, m):
    """Exact subset generating functions, without sequential sampling."""
    pool, r = sum(blocks), max(blocks)
    assert blocks[0] == r and pool >= 2 * m * m
    # Coefficients count subsets, weighted subsets, and weighted subsets
    # with one extra factor two if the designated block was hit.
    def coefficient(mark):
        p = [1] + [0] * m
        for j, size in enumerate(blocks):
            q = [comb(size, k) << (k if mark and j == 0 else max(k - 1, 0))
                 for k in range(min(size, m) + 1)]
            p = [sum(p[i - k] * q[k] for k in range(min(i + 1, len(q))))
                 for i in range(m + 1)]
        return p[m]

    base = comb(pool, m)
    repeat = coefficient(False)
    designated = coefficient(True)
    assert designated <= 2 * repeat <= (base << r)
    return Fraction(designated, base << r)


def profiles():
    for m, pool in [(2, 8), (3, 32), (6, 128), (9, 256)]:
        if m <= 3:
            cases = set(partitions(pool, pool))
        else:
            cases = set()
            for r in range(1, pool + 1):
                full, rest = divmod(pool, r)
                cases.add((r,) * full + ((rest,) if rest else ()))
                cases.add((r,) + (1,) * (pool - r))
        peak = max(profile(row, m) for row in cases)
        print("m", m, "N", pool, "profiles", len(cases), "peak per designated monomial", peak)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    audit_graph("K4", 4, list(combinations(range(4), 2)))
    audit_graph("K3,3", 6, list(product(range(3), range(3, 6))))
    profiles()
