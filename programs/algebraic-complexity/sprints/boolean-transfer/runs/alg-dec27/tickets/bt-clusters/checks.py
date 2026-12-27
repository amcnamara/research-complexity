"""Exact finite controls for clusters.md and projection.md. Standard library."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def parity(mask):
    return (-1) ** mask.bit_count()


def sections(n, edges):
    return [sum(1 << i for i, (v, w) in enumerate(edges)
                if ((a >> v) ^ (a >> w)) & 1) for a in range(1 << n)]


def layout(cut, b):
    # Enumerate the last block of each ordered partition.
    cost, path = [0], [(0,)]
    for a in range(1, len(cut)):
        _, prev = min((cost[u], u) for u in range(a)
                      if (u & a) == u and (a ^ u).bit_count() <= b)
        cost.append(max(cut[a], cost[prev]))
        path.append(path[prev] + (a,))
    return cost[-1], path[-1]


def connected_at(cut, b, d):
    # Unordered moves can simultaneously add and delete vertices.
    live = set(a for a, value in enumerate(cut) if value <= d)
    component = {0}
    while True:
        more = {a for a in live - component
                if any((a ^ c).bit_count() <= b for c in component)}
        if not more:
            return len(cut) - 1 in component
        component |= more


def all_small_graphs():
    graphs = budgets = 0
    for n in (4, 5):
        all_edges = list(combinations(range(n), 2))
        for bits in product((0, 1), repeat=len(all_edges)):
            edges = [e for e, use in zip(all_edges, bits) if use]
            cut = [c.bit_count() for c in sections(n, edges)]
            if 0 in cut[1:-1]:
                continue
            graphs += 1
            h = min(Q(cut[a], a.bit_count()) for a in range(1, 1 << n)
                    if 2*a.bit_count() <= n)
            degree = max(cut[1 << v] for v in range(n))
            for b in range(1, n):
                w, _ = layout(cut, b)
                assert connected_at(cut, b, w)
                assert not connected_at(cut, b, w-1)
                s = (n-b+1)//2
                assert w >= h*s
                if 2*b >= n:
                    assert w <= degree*s
                budgets += 1
    assert graphs == 38 + 728
    print("connected labeled graphs", graphs, "block budgets", budgets)


def cancellation():
    # Point masses on supported rows span all tables. Check each class in (2).
    cases = 0
    for n in range(4, 8):
        all_v = (1 << n) - 1
        for bad in range(1, all_v + 1):
            if parity(bad) != -1:
                continue
            for u in range(1, all_v):
                if not (bad & u):
                    continue
                totals = Counter()
                for a in range(1 << n):
                    totals[a & ~u] += parity(bad & a)
                assert not any(totals.values())
                cases += 1
    print("point-mass cancellations", cases)


def spectra():
    graphs = [
        (4, list(combinations(range(4), 2))),
        (5, list(combinations(range(5), 2))),
        (6, [(i, (i+1) % 6) for i in range(6)]),
        (6, list(product(range(3), range(3, 6)))),
        (7, [(i, i+1) for i in range(6)] + [(1, 4), (2, 5)]),
    ]
    tests = 0
    for n, edges in graphs:
        m = len(edges)
        delta = sections(n, edges)
        cut = [c.bit_count() for c in delta]
        deg = max(cut[1 << i] for i in range(n))
        # Enumerate all actual edge sign assignments with one charged vertex.
        multiplicity = Counter()
        for bits in range(1 << m):
            bad = 1
            for j, (u, v) in enumerate(edges):
                if bits & (1 << j):
                    bad ^= (1 << u) | (1 << v)
            multiplicity[bad] += 1
        assert set(multiplicity.values()) == {2**(m-n+1)}
        assert len(multiplicity) == 2**(n-1)
        assert all(parity(bad) == -1 for bad in multiplicity)
        states = range(1 << n)
        signs = {bad: [parity(bad & a) for a in states] for bad in multiplicity}
        for b in range(1, n):
            w, path = layout(cut, b)
            s = (n-b+1)//2
            for numer, denom in [(1, 1), (1, 3), (1, 2**(2*m))]:
                # Scale every table by the denominator for integer arithmetic.
                total = Counter()
                degrees = []
                gain = 0
                for a, c in zip(path, path[1:]):
                    block = a ^ c
                    values = {}
                    for bad, y in signs.items():
                        v = denom * (block & bad).bit_count() - numer * ((y[a]-y[c])//2)
                        assert v >= 0 and ((block & bad) or not v)
                        values[bad] = v
                        total[bad] += v
                    for z in states:
                        moment = sum(v * signs[bad][z] for bad, v in values.items())
                        if moment:
                            degrees.append(cut[z])
                        if z.bit_count() >= s > (z & ~block).bit_count():
                            assert (n - z.bit_count()) >= s
                            gain += moment
                assert all(v == denom * bad.bit_count() - numer for bad, v in total.items())
                assert max(degrees) == max(w, deg)
                if s >= 2:
                    assert gain == numer * len(signs)
                tests += 1
    print("sharp spectra and scaled sums", tests)


def projection():
    # Eight live roles, two pinned outside roles and eight unused partners.
    # The target coefficient is 3. A higher term leaks if the pins are fixed
    # at positive data signs. All allowed selector choices are separate bits.
    target = Counter()
    wrong = Counter()
    leakage = 0
    for bits in product((0, 1), repeat=8):
        cells = [(i, j) for i, j in product(range(2), repeat=2)]
        roles = [2*i + bits[i] for i in range(2)]
        roles += [4*bits[2+u] + u for u in range(4)]
        roles += [4 + 2*bits[6+j] + j for j in range(2)]
        mon = tuple(ij for u, ij in enumerate(cells) if bits[2+u])
        d = len(set(roles))
        if d == 8:
            value = wrong_value = 0
            for z in product((-1, 1), repeat=8):
                y = prod(z[i] for i in roles)
                for p, q in product((-1, 1), repeat=2):
                    f = 15 + 3*y + 4*y*p*q + z[roles[0]] - p
                    value += f * prod(z)
                    if p == q == 1:
                        wrong_value += f * prod(z)
            target[mon] += Q(value, 1024)
            wrong[mon] += Q(wrong_value, 256)
        else:
            # Symmetric collision table with coefficient one at every top
            # set containing the image. A single coefficient always leaks.
            leakage += 1
            weights = {j: Q((-1)**j, comb(8, j)) for j in range(9)}
            assert sum(weights[j] * comb(8-d, j) * comb(8, j)
                       for j in range(9-d)) == 0
    assert target == {((0, 0), (1, 1)): 3, ((0, 1), (1, 0)): 3}
    assert set(wrong.values()) == {7} and leakage == 254
    print("weighted injection coefficients", list(target.values()),
          "collisions removed", leakage)


if __name__ == "__main__":
    all_small_graphs()
    cancellation()
    spectra()
    projection()
