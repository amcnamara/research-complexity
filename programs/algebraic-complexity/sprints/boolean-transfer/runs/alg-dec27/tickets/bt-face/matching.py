"""Finite checks for the separation and rank arguments. No LP solver required."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def parity_test(length):
    """Build separate left and right factors for one parity test."""
    words = list(product((0, 1), repeat=length))
    features = list(product(range(length), (0, 1), (0, 1)))
    left = {x: {j for j, (i, s, a) in enumerate(features)
                if s == sum(x[:i]) % 2 and a == x[i]} for x in words}
    for y in words:
        right = []
        for i, s, a in features:
            u, b = sum(y[:i]) % 2, y[i]
            right.append((a != b) + (s != u) - ((s ^ a) != (u ^ b)))
        assert min(right) >= 0
        for x in words:
            gap = (sum(x) - sum(y)) % 2
            assert sum(right[j] for j in left[x]) + gap == sum(a != b for a, b in zip(x, y))


def six_vertices():
    vertices = range(6)
    edges = list(combinations(vertices, 2))
    bits = [1 << i for i in range(len(edges))]
    universe = range(1 << len(edges))
    star = [sum(e for e, pair in zip(bits, edges) if v in pair) for v in vertices]
    root_checks = [(star[0], 0)]
    for e, (u, v) in zip(bits, edges):
        if u != 0:
            root_checks.append((e | (star[0] & (star[u] | star[v])), 1))
    cuts = {sum(e for e, (u, v) in zip(bits, edges) if (u in side) != (v in side))
            for size in (1, 3, 5) for side in combinations(vertices, size)}
    no_masks = {universe.stop - 1 - cut for cut in cuts}
    assert len(no_masks) == 16
    covers, odd, joins, pm = set(), set(), set(), set()
    for x in universe:
        degrees = [(x & s).bit_count() for s in star]
        if min(degrees):
            covers.add(x)
        if all(d % 2 for d in degrees):
            joins.add(x)
        if all(d == 1 for d in degrees):
            pm.add(x)
        if all(x & c for c in cuts):
            odd.add(x)
        assert (x in no_masks) == all((x & m).bit_count() % 2 == p for m, p in root_checks)
    assert pm <= joins <= odd < covers
    assert {x for x in covers if x.bit_count() == 3} == pm
    assert {x for x in odd if all(x ^ e not in odd for e in bits if x & e)} <= joins
    assert {y for y in universe if y not in odd and
            all(y | e in odd for e in bits if not y & e)} == no_masks
    for x in joins:
        assert all((x & c).bit_count() % 2 == 1 for c in cuts)
    for x in pm:
        for y in no_masks:
            shore = {0} | {v for v in vertices if star[v] & star[0] & y}
            crossing = sum(e & x != 0 and (u in shore) != (v in shore)
                           for e, (u, v) in zip(bits, edges))
            assert len(shore) % 2
            assert (x & ~y).bit_count() == crossing
            assert (x ^ y).bit_count() == y.bit_count() - 3 + 2 * crossing
    # Test the reductions on a product of every extreme pair with nontrivial edits.
    for j in joins:
        for y_max in no_masks:
            x = j | star[0]
            y = y_max & ~star[1]
            added, removed = x ^ j, y ^ y_max
            assert x in odd and y not in odd
            assert (x & ~y).bit_count() == (
                (j & ~y_max).bit_count() + (added & ~y).bit_count() + (j & removed).bit_count()
            )
            assert (x ^ y).bit_count() == (j ^ (y & ~added)).bit_count() + (added & ~y).bit_count()
            assert (x ^ y).bit_count() == ((x | removed) ^ y_max).bit_count() + (x & removed).bit_count()
    # All columns against every perfect matching, including nonmatching yes inputs.
    # The nonnegative left factor is exactly the matching incidence vector.
    checked = 0
    for y in universe:
        if y in pm:
            continue
        s = next(s for s in star if (s & y).bit_count() != 1)
        k = (s & y).bit_count()
        coeff = Counter()
        for e, (u, _) in zip(bits, edges):
            if s & e:
                if k:
                    coeff[e] += k - 2 + 2 * int(not (e & y))
            elif y & e:
                coeff.update(f for f in bits if f != e and star[u] & f)
            else:
                coeff[e] += 1
        assert min(coeff.values()) >= 0
        for x in pm:
            assert sum(coeff[e] for e in bits if e & x) == (x ^ y).bit_count() - 1
            checked += 1
    # On K6 the non-singleton splits give two disjoint triangles.
    # Doubled coordinates of a half-triangle point equal the Boolean mask itself.
    triangles = [y for y in no_masks if y.bit_count() == 6]
    for y in triangles:
        assert y in covers and y not in odd
        assert all((y & s).bit_count() == 2 for s in star)
        assert all((x & ~y).bit_count() >= 1 for x in pm)
    # All yes inputs against sample rejecting columns for edge covers.
    # The chosen star and the remaining missing bits depend only on the column.
    for y in [0, 1] + [universe.stop - 1 - s for s in star]:
        s = next(s for s in star if not s & y)
        for x in covers:
            residual = (x & s).bit_count() - 1 + (x & ~s & ~y).bit_count()
            assert residual >= 0 and residual + 1 == (x & ~y).bit_count()
            assert residual + 1 + (y & ~x).bit_count() == (x ^ y).bit_count()
    assert len(triangles) == 10
    print(f"K6: {len(covers)} covers, {len(odd)} even-component graphs, "
          f"{len(joins)} odd factors, {len(pm)} perfect matchings, {checked} matching pairs")


def fractional_bridge(n):
    """Exact primal point at distance 1/(n-1) from an odd split."""
    s = n // 2
    assert n == 2*s and s % 2 and s >= 3
    side = lambda i: i // s
    start = lambda i: side(i) * s
    vertices = range(n)
    cap = Fraction(1, n - 1)
    z = {(a, b): (1 if side(a) == side(b) else cap if (a, b) == (0, s) else 0)
         for a, b in combinations(vertices, 2)}
    assert sum(w for (a, b), w in z.items() if side(a) != side(b)) == cap
    for root in vertices:
        # Uniform mixture of even sets, each the root side plus one opposite node.
        sets = [{i for i in vertices if side(i) == side(root)} | {j}
                for j in vertices if side(j) != side(root)]
        assert all(len(a) % 2 == 0 for a in sets)
        r = [Fraction(sum(i in a for a in sets), s) for i in vertices]
        assert r[root] == 1
        flow = Counter()
        for v in vertices:
            path = [root, v] if side(root) == side(v) else [root, start(root), start(v), v]
            for a, b in zip(path, path[1:]):
                if a != b:
                    flow[a, b] += r[v]
        for (a, b), w in z.items():
            assert abs(r[a] - r[b]) <= 1 - w
            assert flow[a, b] + flow[b, a] <= (n - 1) * w
        for i in vertices:
            received = sum(flow[j, i] - flow[i, j] for j in vertices)
            assert received == (r[i] if i != root else 1 - sum(r))
    print(f"K{n}: exact bridge and all {n} root flows at {cap}")


if __name__ == "__main__":
    for length in range(1, 8):
        parity_test(length)
    six_vertices()
    for size in (6, 10, 14):
        fractional_bridge(size)
