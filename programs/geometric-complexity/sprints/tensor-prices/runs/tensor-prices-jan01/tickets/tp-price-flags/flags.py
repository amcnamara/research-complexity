"""Finite arithmetic controls for the two-anchor face. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd
from collections import Counter

checks = Counter()


def sets(labels, size):
    return map(frozenset, combinations(labels, size))


def subsets(labels):
    for count in range(len(labels) + 1):
        yield from sets(labels, count)


def rank(rows):
    """Exact elimination of small integer matrices, simplifying each row."""
    pivots = {}
    for row in rows:
        w = list(row)
        for i in range(len(w)):
            if not w[i]:
                continue
            if i not in pivots:
                pivots[i] = w
                break
            v = pivots[i]
            w = [v[i] * a - w[i] * b for a, b in zip(w, v)]
            scale = gcd(*w) or 1
            w = [a // scale for a in w]
    return len(pivots)


def g(j):
    return (j - 1) * (j - 2) // 2


def face(r):
    k = 3 * r
    all_labels = frozenset(range(k))
    anchors = frozenset((0, 1))
    data = frozenset(range(2, 2 * r))
    fillers = frozenset(range(2 * r, k))
    edges = list(sets(all_labels, 2))
    data_edges = list(sets(data, 2))
    dim = 1 + len(data) + len(data_edges)
    center = []
    directions = set()
    for mask in sets(all_labels, r):
        j = len(mask & anchors)
        trace = mask & data
        p = {i: int(i in mask) for i in data}
        h = {i: (1 - j) * p[i] for i in data}
        y = [int(e <= mask) for e in data_edges]
        projected = (g(j), *h.values(), *y)
        directions.add(projected)
        assert all(x <= 0 for x in h.values()) if j else sum(h.values()) == len(trace)
        if not any(projected):
            center.append([int(e <= mask) for e in edges])
        assert (not any(projected)) == (j == 1 and len(trace) <= 1 or j == 2 and not trace)
        if r <= 4:
            for s in subsets(data):
                expected = g(j + len(trace & s))
                assert g(j) - sum(h[i] for i in s) + sum(
                    val for val, e in zip(y, data_edges) if e <= s
                ) == expected
                checks["word projections"] += 1
        checks["mask projections"] += 1
    assert rank(center) == len(edges) - dim
    assert dim == 2 * r**2 - 3 * r + 2
    assert rank(directions) == dim
    for idx in range(1, dim):
        target = [0] * dim
        target[idx] = -1 if idx <= len(data) else 1
        assert tuple(target) in directions
    for trace in subsets(data):
        if len(trace) > r:
            continue
        signed = (1, *(int(i in trace) for i in data),
                  *(int(e <= trace) for e in data_edges))
        assert signed in directions
        # Average over all legal fills and compare every copied-filler and
        # filler-filler coordinate with the quadratic formulas.
        f = r - len(trace)
        completions = list(sets(fillers, f))
        for e in sets(fillers, 2):
            assert F(sum(e <= a for a in completions), len(completions)) == F(f * (f - 1), r * (r - 1))
        for i, b in product(data, fillers):
            assert F(sum(b in a and i in trace for a in completions), len(completions)) == F((i in trace) * f, r)
        checks["filled traces"] += 1
    checks["span checks"] += 2


def gates():
    # Includes a repeated child, shared ANDs and shared ORs.
    graph = (("or", 0, 1), ("and", 2, 3), ("or", 5, 6), ("and", 4, 5),
             ("or", 6, 8), ("and", 7, 9), ("or", 10, 10))
    vals = []
    for inputs in product((0, 1), repeat=5):
        v = list(inputs)
        for kind, a, b in graph:
            v.append(max(v[a], v[b]) if kind == "or" else min(v[a], v[b]))
        vals.append(v)
    for y in vals:
        if y[-1]:
            continue
        for prefer_right in (False, True):
            q = [0] * len(y)
            q[-1] = 1
            sent = {}
            for i in reversed(range(5, len(y))):
                kind, a, b = graph[i-5]
                if q[i]:
                    assert y[i] == 0
                if kind == "or":
                    children = (a, b)
                else:
                    children = (b,) if y[a] or (prefer_right and not y[b]) else (a,)
                sent[i] = children
                for child in children:
                    q[child] += q[i]
            for x in vals:
                if not x[-1]:
                    continue
                terms = [(sum(x[j] for j in js) - x[i]) * q[i] for i, js in sent.items()]
                assert min(terms) >= 0
                assert all(not (q[i] and y[i]) for i in range(5))
                assert sum(x[i] * q[i] for i in range(5)) == 1 + sum(terms)
                checks["wire payments"] += 1


def conditioning():
    # Perturb the upper and lower bounds in the unfavorable directions.
    universe = frozenset(range(7))
    for count in range(3):
        missing = frozenset(range(count))
        for mask in subsets(universe):
            Z = int(not missing & mask)
            for tau in (F(0), F(1, 800)):
                upper = 1 - tau - sum(int(i in mask) + tau for i in missing)
                upper += sum(int(e <= mask) - tau for e in sets(missing, 2))
                assert Z <= upper + 4 * tau
                for i in universe - missing:
                    lower = int(i in mask) + tau
                    lower -= sum(int({i, j} <= mask) - tau for j in missing)
                    assert lower - 3 * tau <= int(i in mask) * Z
                    checks["anchor conditions"] += 1
                assert sum(Z * (i in mask) for i in universe - missing) <= len(mask) * Z


def interpolation():
    for d in range(1, 49):
        nodes = [1 + 256 * i**2 for i in range(d + 1)]
        coefficients = []
        for i, x in enumerate(nodes):
            c = F(1)
            for j, y in enumerate(nodes):
                if i != j:
                    c *= F(2-y, x-y)
            if i:
                ratio = F(2 * factorial(d)**2, factorial(d-i) * factorial(d+i))
                assert abs(c) <= ratio / (256 * i**2) <= F(2, 256 * i**2)
            coefficients.append(c)
        assert sum(coefficients) == 1
        assert 12 * sum(map(abs, coefficients[1:])) < F(2, 5)
        for j in range(d + 1):
            assert sum(c * x**j for c, x in zip(coefficients, nodes)) == 2**j
            checks["interpolation identities"] += 1


def group_law(t, q):
    banks = [[tuple(range((b*t+j)*q, (b*t+j+1)*q)) for j in range(t)] for b in range(2)]
    masks = [frozenset(a) for bank in banks for a in product(*bank)]
    for active in subsets(range(t)):
        word = set().union(*(bank[j] for bank in banks for j in active))
        assert all(len(a & word) == len(active) for a in masks)
        assert sum(g(len(a & word)) for a in masks) == len(masks) * g(len(active))
        checks["group toggles"] += 1
    for a, b in combinations(range(2*t*q), 2):
        pair = F(sum({a, b} <= m for m in masks), len(masks))
        assert pair == (F(1, 2*q*q) if a//(t*q) == b//(t*q) and a//q != b//q else 0)
        checks["bank pairs"] += 1
    # A positive monomial of a distinct-group degree j must keep all j groups.
    keep = t // 2
    retained = list(sets(range(t), keep))
    for support in subsets(range(t)):
        j = len(support)
        observed = F(sum(support <= b for b in retained), len(retained))
        assert observed == F(comb(keep, j), comb(t, j)) <= F(keep, t)**j
        checks["restriction probabilities"] += 1


if __name__ == "__main__":
    gates()
    for r in (3, 4, 5):
        face(r)
    conditioning()
    interpolation()
    for dims in ((3, 3), (4, 4), (6, 2)):
        group_law(*dims)
    print(dict(sorted(checks.items())))
