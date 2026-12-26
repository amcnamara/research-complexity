"""Finite checks of the balanced-sign CNF and its degree window. Standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod

PM = (-1, 1)


def cubes(names, signs):
    return frozenset(zip(names, signs))


def triples(names, flips, weights):
    assert len(set(names)) == 4
    for i, weight in enumerate(weights):
        for s in PM:
            yield frozenset((v, f*s) for k, (v, f) in enumerate(zip(names, flips))
                            if k != i), weight


def addition(p, q, r):
    return list(triples(("M", p, q, r), (1, -1, -1, 1), (-1, 1, 1, 1)))


def copy(j, c):
    return list(triples(("A"+j, "B"+j, "M", c), (1, 1, -1, -1), (1, 1, -1, -1)))


def exposed(j):
    return [(cubes(("A"+j, "B"+j, "D"+j), (s, -s, d)), 1)
            for s, d in product(PM, repeat=2)]


def rows(t):
    return [row for i in range(t) for row in (
        (f"a{i}", f"c{i}"), (f"b{i}", f"c{i}"), (f"a{i}", f"b{i}", f"a{i+1}"))]


def weights(t, seed):
    w = {"a0": seed}
    for i in range(t):
        z = w[f"a{i}"]
        w.update({f"b{i}": z, f"c{i}": 1-z, f"a{i+1}": 1-2*z})
    return w


def identity(terms):
    # Multilinear coefficients on sign blocks, after clearing a common denominator.
    scale = 32
    total = Counter()
    for u, w in terms:
        d = w * (scale >> len(u))
        for k in range(len(u)+1):
            for sub in combinations(u, k):
                total[frozenset(v for v, s in sub)] += d*prod(s for v, s in sub)
    assert {m: c for m, c in total.items() if c} == {frozenset(): scale}


def mass(terms, b):
    merged = Counter()
    for u, w in terms:
        merged[u] += w
    return sum(abs(w)*2**((b-1)*len(u)) for u, w in merged.items())


def build(t):
    R = rows(t)
    names = sorted(set().union(*R))
    leaves = [f"L{i}" for i in range(len(R))]
    nodes = {v: {i} for i, v in enumerate(leaves)}

    def tree(xs):
        u = xs[0]
        terms = []
        for v in xs[1:]:
            h = f"H{len(nodes)}"
            assert not nodes[u] & nodes[v]
            nodes[h] = nodes[u] | nodes[v]
            terms.extend(addition(u, v, h))
            u = h
        return u, terms

    root, common = tree(leaves)
    common.extend((cubes(("M", root, "D"), (s, s, d)), -1)
                  for s, d in product(PM, repeat=2))
    common = [(u, -w) for u, w in common]  # 1 - sum(leaves)
    gates = {j: tree([u for u, row in zip(leaves, R) if j in row]) for j in names}
    groups = {}
    for j, (c, subtotal) in gates.items():
        groups[j] = exposed(j) + [(u, -v) for u, v in copy(j, c)] + subtotal
    clauses = [u for u, _ in common] + [u for j in names for u, _ in groups[j]]
    assert len(clauses) == 92*t and all(len(u) == 3 for u in clauses)
    assert len(set(v for u in clauses for v, _ in u)) == 19*t+3

    def proof(seed):
        w = weights(t, seed)
        return common + [(u, c*w[j]) for j in names for u, c in groups[j]]

    allowed = set(clauses)
    escape = list(common)
    for leaf, row in zip(leaves, R):
        j = next(j for j in row if len(nodes[gates[j][0]]) == 2)
        c = gates[j][0]
        for s in PM:
            middle = cubes(("M", leaf, c), (s, -s, s))
            assert middle in allowed
            escape.append((middle, 1))
            guard = cubes(("M", leaf), (s, -s))
            for u, w in exposed(j) + [(x, -v) for x, v in copy(j, c)]:
                if ("M", -s) not in u:
                    escape.append((u | guard, w))
    assert max(map(lambda x: len(x[0]), escape)) == 5
    assert all(any(frozenset(v) in allowed for v in combinations(u, 3)) for u, _ in escape)
    identity(escape)
    for seed in (2, 0, Fraction(1, 3)):
        identity(proof(seed))
    return R, names, nodes, allowed, proof, escape


def row_test(t, raw):
    R, names, nodes, allowed, _, _ = build(t)
    # Enumerate projected sign assignments for each common pad.
    violations = {u: j for j in names for u, _ in exposed(j)}
    patterns = set(v for u in allowed for v, _ in u)
    if raw:
        # For b=1 these are every distinct possible one-literal refinement and bare clause.
        refinements = {(u, None): u for u in allowed}
        for u in allowed:
            for name in patterns - {v for v, _ in u}:
                for sign in PM:
                    refinements[u, (name, sign)] = u | {(name, sign)}
        print("b=1 t=", t, "source-labelled terms checked", len(refinements))
    for i, row in enumerate(R):
        for pad in PM:
            samples = []
            for m, *orientations in product(PM, repeat=len(row)+1):
                a = dict(zip(row, orientations))
                x = {"M": m, "D": pad, **{v: -m if i in ids else m for v, ids in nodes.items()}}
                for j in names:
                    x.update({"A"+j: a.get(j, m), "B"+j: -a[j] if j in a else m, "D"+j: pad})
                active = [u for u in allowed if u <= x.items()]
                assert sorted(violations[u] for u in active) == sorted(row)
                samples.append(set(x.items()))
            if raw:
                for (u, extra), v in refinements.items():
                    hits = sum(v <= sample for sample in samples)
                    expected = Fraction(0)
                    if violations.get(u) in row and ("D"+violations[u], pad) in u:
                        expected = Fraction(1, 2)
                        if extra:
                            expected *= int(extra[1] == pad) if extra[0].startswith("D") else Fraction(1, 2)
                    assert hits == len(samples)*expected


def partial_test(b):
    # Two remaining signs with arbitrary fixed relative sign. The two full
    # blocks distinguish the relative sign, every proper partial pattern fails.
    words = list(product(PM, repeat=b))
    groups = [[x+y for x in words for y in words if prod(x)*prod(y) == s] for s in PM]
    for size in range(2*b):
        for cols in combinations(range(2*b), size):
            for group in groups:
                hist = Counter(tuple(x[i] for i in cols) for x in group)
                assert len(hist) == 2**size and set(hist.values()) == {2**(2*b-1-size)}
    assert set(groups[0]).isdisjoint(groups[1])


if __name__ == "__main__":
    row_test(1, True)
    row_test(2, True)
    row_test(5, False)
    for size in range(1, 6):
        partial_test(size)
    print("t b variables clauses integer_mass rational_mass escape_mass lower_bound_ceil")
    for length, size in ((1, 1), (2, 1), (4, 2), (8, 3), (16, 4), (32, 5), (64, 6)):
        _, _, _, allowed, proof, escape = build(length)
        d = 2**(4*size-2)
        den = 3*2**(2*size-1)
        lower = (2**size*(2**length-d)+den-1)//den
        print(length, size, (19*length+3)*size, len(allowed)*2**(3*(size-1)),
              mass(proof(2), size), mass(proof(Fraction(1, 3)), size),
              mass(escape, size), max(0, lower))
