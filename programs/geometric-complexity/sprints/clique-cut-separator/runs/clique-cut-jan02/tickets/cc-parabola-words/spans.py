"""Exact small instance of disjoint measurement of a sum of backgrounds."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations

m, s = 19, 3
labels = range(m)
edges = list(combinations(labels, 2))
atoms = list(combinations(labels, 3))
bases = [Counter({e: 1 for e in atoms}),
         Counter({e: 1 + sum(e) for e in atoms}),
         Counter({atoms[0]: 1})]
scale = [10**34, 7, 10**23]


def observe(e, pairs):
    return list(combinations(e, 2)) if pairs else list(e)


def readings(law, pairs):
    a = Counter()
    for e, mass in law.items():
        for key in observe(e, pairs):
            a[key] += mass
    return a


def choose(T, columns):
    """Greedy independent coordinates, tracking linear expressions."""
    echelon = {}
    taken, formulas = [], {}
    for e in T:
        v = list(map(Q, columns[e]))
        coeffs = Counter()
        for index, (pivot, mults) in echelon.items():
            factor = v[index]
            if factor:
                v = [a-factor*b for a, b in zip(v, pivot)]
                for k, val in mults.items():
                    coeffs[k] += factor*val
        if not any(v):
            formulas[e] = coeffs
            continue
        index = next(i for i, c in enumerate(v) if c)
        z = v[index]
        d = {k: -val/z for k, val in coeffs.items()}
        d[e] = 1/z
        echelon[index] = ([c/z for c in v], d)
        taken.append(e)
    return taken, formulas


def check(pairs):
    keys = edges if pairs else labels
    obs = [readings(law, pairs) for law in bases]
    columns = {k: tuple(row[k] for row in obs) for k in keys}
    background = {k: sum(x*c for x, c in zip(scale, columns[k])) for k in keys}
    D, tests = set(), []
    t = len(observe(atoms[0], pairs))
    for _ in range(2*t):
        chosen, expr = choose([k for k in keys if k not in D], columns)
        assert not set(chosen) & D
        D.update(chosen)
        tests.append((chosen, expr))
    assert len(D) <= 2*t*len(bases)
    ranks = [len(q) for q, _ in tests]
    assert max(ranks) > min(ranks)
    retained = set(keys) - D
    for chosen, expr in tests:
        for k in retained:
            assert set(expr[k]) <= set(chosen)
            for obs_row in obs:
                assert sum(w*obs_row[c] for c, w in expr[k].items()) == obs_row[k]
    exceptional = [e for e in atoms if len(set(observe(e, pairs)) & D) >= 1+int(pairs)]
    if pairs:
        assert 2*len(exceptional) <= min(len(D)*(len(D)-1), len(D)*(m-2))
    else:
        assert 2*len(exceptional) <= len(D)*(m-1)*(m-2)
    assert 0 < len(exceptional) < len(atoms)
    clean_total = contaminated = partial = 0
    # On a clean set the sampled readings are exactly the background.
    predicted = [{k: sum(w*background[c] for c, w in expr[k].items()) for k in retained}
                 for chosen, expr in tests]
    for j, e in enumerate(atoms):
        mass = 1 if j % 2 else 10**39
        V = readings({e: mass}, pairs)
        Y = {k: V[k]+background[k] for k in keys}
        hits = 0
        for (chosen, _), b in zip(tests, predicted):
            if any(k in V for k in chosen):
                hits += 1
                continue
            recovered = {k: Y[k]-b[k] for k in retained}
            assert all(recovered[k] == V[k] for k in retained)
            clean_total += 1
            P = Counter()
            for k, value in recovered.items():
                if value:
                    for label in (k if pairs else [k]):
                        P[label] += value
            assert set(P) <= set(e)
            if e not in exceptional:
                assert all(P[i] >= mass for i in e)
                partial += int(pairs and min(P.values()) == mass)
        contaminated += hits
        assert hits <= t
    assert contaminated and (partial or not pairs)
    print('pair' if pairs else 'label', 'ranks', ranks, 'exceptional', len(exceptional),
          'clean', clean_total, 'contaminated', contaminated, 'one edge omitted', partial)


for use_pairs in (False, True):
    check(use_pairs)
for d in range(1, 20):
    for j in range(20):
        assert (d+j-1)*(d+j-2) == (d-1)*(d-2)+2*(d-1)*j+j*(j-1)
        assert (d-1)*(d-2) >= 0
print('380 padded hit checks')
