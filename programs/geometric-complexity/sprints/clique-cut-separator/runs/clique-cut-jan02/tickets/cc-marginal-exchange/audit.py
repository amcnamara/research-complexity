"""Exact replay of one admissible localization path per planted example.
Use the planting to audit guesses, never to supply an observable feature.
This check does not search for the successful path or solve a moment display.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm
from random import Random

from core import basis, dot, interpolation, pivots


def replay(cells, counts, residual, flat=0):
    k = len(cells)
    r, q = k//3, max(cells)+1
    labels = range(k)
    sizes = Counter(cells)
    assert k == 3*r and len(sizes) == q
    theta = [[F(flat) if i != j or sizes[i] > 1 else F()
              for j in range(q)] for i in range(q)]
    for n, w in counts:
        assert w > 0 and sum(n) == r and all(0 <= x <= sizes[i] for i, x in enumerate(n))
        for i, j in product(range(q), repeat=2):
            denom = sizes[i]*(sizes[j]-int(i == j))
            if denom:
                theta[i][j] += w*F(n[i]*(n[j]-int(i == j)), denom)
    masks = [[int(i in a) for i in labels] for a, _ in residual]
    weights = [w for _, w in residual]
    assert all(w > 0 for w in weights) and all(sum(a) == r for a in masks)
    rank = len(basis(dict(enumerate(masks))))
    p = q+rank

    def entries(tags, atoms):
        return [[theta[tags[i]][tags[j]]+sum(w*a[i]*a[j] for w, a in zip(weights, atoms))
                 for j in labels] for i in labels]

    true = entries(cells, masks)
    den = lcm(*(x.denominator for row in true for x in row))
    observed = [[int(den*x) if i != j else 0 for j, x in enumerate(row)]
                for i, row in enumerate(true)]
    assert max(map(max, observed)).bit_length() < comb(k, 2)
    selected, _ = pivots([[F(x) for x in row] for row in observed])
    check, diagonal = pivots(true)
    assert check == selected
    t = len(selected)//2
    X = set(diagonal)
    assert t+len(X) <= p
    other = sorted(set(labels)-set(selected))
    normal = sorted(set(other)-X)
    features = {i: [observed[i][j] for j in selected] for i in other}

    def row(i, b):
        return features[i]+[int(b == j) for j in range(q)]

    # Certify a legal sequence of takes and skips and of extra basis guesses.
    idx = []
    skipped = 0
    for i in other:
        if len(basis({j: features[j] for j in idx+[i]})) == len(idx):
            continue
        if i in X:
            skipped += 1
        else:
            idx.append(i)
    rows = {i: row(i, cells[i]) for i in normal}
    chosen = basis({i: rows[i] for i in idx+normal})
    assert skipped <= p-t and chosen[:len(idx)] == idx
    assert len(chosen)-len(idx) <= q and len(chosen) <= 2*p+q
    at = interpolation(rows, chosen)
    coeff = {(i, b): at(row(i, b)) for i in other for b in range(q)}
    coeff = {pair: a for pair, a in coeff.items() if a is not None}
    strings = [tuple(a[i] for i in chosen) for a in masks]

    def integral(pair, z):
        return dot(coeff[pair], z).denominator == 1

    witnesses = []
    for pair in coeff:
        if pair[0] in X or not all(integral(pair, z) for z in witnesses):
            continue
        bad = next((z for z in strings if not integral(pair, z)), None)
        if bad is not None:
            witnesses.append(bad)
    assert len(witnesses) < q
    groups = {i: tuple(b for b in range(q) if (i, b) in coeff and
                       all(integral((i, b), z) for z in witnesses)) for i in other}
    assert all(g == h or set(g).isdisjoint(h) for g, h in product(set(groups.values()), repeat=2))
    for i in normal:
        assert cells[i] in groups[i]
        for z, a in zip(strings, masks):
            assert dot(coeff[i, cells[i]], z) == a[i]
            assert all(dot(coeff[i, b], z) in (0, 1) for b in groups[i])

    empty = {i for i in other if not groups[i]}
    assert empty <= X
    core = set(selected) | empty
    group_sites = {g: [i for i in other if i not in chosen and groups[i] == g]
                   for g in set(groups.values()) if g}
    for sites in group_sites.values():
        core.update(sites[:p])
    for z in product((0, 1), repeat=len(chosen)):
        for b in range(q):
            defects = {i for i in other if b in groups[i] and dot(coeff[i, b], z) not in (0, 1)}
            if len(defects) <= p:
                core.update(defects)
    assert len(core) <= 3*p+q*p+q*p*(2*p+q+1)**2

    # Swap unseen exceptional sites and reconstruct all ordinary sites together.
    tags = cells.copy()
    atoms = [a.copy() for a in masks]
    new_x = X.copy()
    for i in sorted(X-core):
        j = next(j for j in group_sites[groups[i]][:p] if j not in new_x)
        assert j in core and j not in chosen
        tags[i], tags[j] = tags[j], tags[i]
        for a, z in zip(atoms, strings):
            b = dot(coeff[i, tags[i]], z)
            a[i], a[j] = b, a[j]+a[i]-b
            assert a[i] in (0, 1) and a[j] in (0, 1)
        new_x.remove(i)
        new_x.add(j)
    assert new_x <= core and Counter(tags) == sizes
    middle = entries(tags, atoms)
    assert all(middle[i][j] == true[i][j] for i, j in combinations(labels, 2))
    assert set(pivots(middle)[1]) == new_x
    nominal = [0]*k
    for i in chosen:
        nominal[i] = tags[i]
    for g, sites in group_sites.items():
        for inside in (False, True):
            part = [i for i in sites if (i in core) == inside]
            proposal = sorted(g[0] if i in new_x else tags[i] for i in part)
            for i, b in zip(part, proposal):
                nominal[i] = b
            ordinary = [i for i in part if i not in new_x]
            goal = Counter(tags[i] for i in ordinary)
            actual = Counter(nominal[i] for i in ordinary)
            spare = actual-goal
            lack = list((goal-actual).elements())
            assert len(lack) <= len(part)-len(ordinary)
            for i in ordinary:
                b = nominal[i]
                tags[i] = b
                if spare[b]:
                    spare[b] -= 1
                    tags[i] = lack.pop()
            assert not lack
    assert Counter(tags) == sizes

    def compare(a, template):
        wrong = {i for i in labels if a[i] != template[i]}
        assert wrong <= core and len(wrong) <= 2*p

    compare(tags, nominal)
    for a, z in zip(atoms, strings):
        template = [0]*k
        for i in other:
            if groups[i]:
                b = dot(coeff[i, nominal[i]], z)
                template[i] = b if b in (0, 1) else 0
            if i not in new_x:
                a[i] = dot(coeff[i, tags[i]], z)
        compare(a, template)
        assert set(a) <= {0, 1} and sum(a) == r
    assert entries(tags, atoms) == middle
    return len(witnesses), len(X-core), sum(i != j for i, j in zip(cells, tags)), len(core)


def contrast(seed, fractional):
    r = 20
    perm = Random(seed).sample(range(3*r), 3*r)
    a, b = set(perm[:r]), set(perm[r:2*r])
    cells = [0 if i in a else 1 if i in b else 2 for i in range(3*r)]
    if fractional:
        masks = []
        for j in range(0, r, r//4):
            c = (a-set(perm[j:j+r//4])) | set(perm[r+j:r+j+r//4])
            masks.extend([c, (a | b)-c])
        mass = F(r-1, 2)
    else:
        masks = [a, b]
        mass = 2*(r-1)
    return replay(cells, [([r//2, r//2, 0], mass)], [(m, F(1, len(masks))) for m in masks])


def hidden(seed):
    r = 16
    n = 2*r-3
    cells = [0]*(r-2) + [1]*n + [2]
    Random(seed).shuffle(cells)
    cells.extend([3]*4)
    pad = {i for i, g in enumerate(cells) if g == 0}
    masks = [(pad | set(e), 1) for e in combinations(range(3*r-4, 3*r), 2)]
    return replay(cells, [([r-2, 2, 0, 0], comb(n, 2)), ([r-2, 1, 0, 1], 4*n)], masks)


def tiny(seed):
    r = 12
    cells = [0, 1]+[2]*(r-1)+[3]*(2*r-1)
    rng = Random(seed)
    rng.shuffle(cells)
    pool = [i for i, g in enumerate(cells) if g in (2, 3)]
    masks = [({cells.index(g)} | set(rng.sample(pool, r-1)), w)
             for g, w in enumerate((1, 2**257-1))]
    return replay(cells, [([1, 0, r-2, 1], 37)], masks, flat=2**541)


if __name__ == "__main__":
    cases = {"integral": lambda s: contrast(s, False),
             "fractional": lambda s: contrast(s, True), "hidden": hidden, "tiny": tiny}
    for name, method in cases.items():
        trials = [method(s) for s in range(8)]
        print(name, "witnesses, exchanges, tag changes, core size (totals)", tuple(map(sum, zip(*trials))))
        if name == "hidden":
            assert all(swaps == 4 for _, swaps, _, _ in trials)
        if name == "integral":
            assert all(w == 0 and changes > 0 for w, _, changes, _ in trials)
        if name == "fractional":
            assert all(w == 1 and changes == 0 for w, _, changes, _ in trials)
    assert replay([0]*9, [], [])[:3] == (0, 0, 0)
