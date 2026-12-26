"""Exact expansion tests for sparse resets and the local-reference variant."""
from collections import Counter
from fractions import Fraction
from itertools import product

from check import PM, addition, copy, cubes, exposed, identity, mass, rows, weights


def rebind(terms, ref):
    return [(frozenset((ref if v == "M" else v, s) for v, s in u), w)
            for u, w in terms]


def edge(p, m, n):
    if m == n:
        return []
    return [(cubes((p, m, n), (s, a, -a)), int(s != a)-int(s != -a))
            for s, a in product(PM, repeat=2)]


def scaled(terms, scale):
    return [(u, w*scale) for u, w in terms if w*scale]


def verify(t, local, spacings):
    table = rows(t)
    inc = {j: [i for i, r in enumerate(table) if j in r]
           for j in sorted(set().union(*table))}
    stage = {}
    subtree = {}

    def ref(v):
        return "M"+v if local else "M"

    def node(ids, k):
        v = "v"+str(len(subtree))
        subtree[v] = ids
        stage[v] = stage[ref(v)] = k
        return v

    leaves = [node({i}, i//3) for i in range(3*t)]

    def tree(ids):
        p = leaves[ids[0]]
        terms = []
        for i in ids[1:]:
            q = leaves[i]
            r = node(subtree[p] | subtree[q], i//3)
            terms.extend(rebind(addition(p, q, r), ref(r)))
            for child in (p, q):
                terms.extend(edge(child, ref(child), ref(r)))
            p = r
        return p, terms

    root, errors = tree(range(3*t))
    stage["D"] = t-1
    common = scaled(errors, -1) + [(cubes((root, ref(root), "D"), (s, s, d)), 1)
                                  for s, d in product(PM, repeat=2)]
    groups = {}
    outputs = {}
    for j, ids in inc.items():
        z, errors = tree(ids)
        outputs[j] = z
        for name in ("A", "B", "D"):
            stage[name+j] = ids[-1]//3
        groups[j] = exposed(j) + scaled(rebind(copy(j, z), ref(z)), -1) + errors

    def assemble(w):
        return common + [pair for j in inc for pair in scaled(groups[j], w[j])]

    clauses = [u for u, _ in assemble(weights(t, 2))]
    allowed = set(clauses)
    assert len(clauses) == (148*t-16 if local else 92*t)
    assert all(len(u) == 3 for u in clauses)
    occurrence = Counter(v for u in clauses for v, _ in u)
    assert set(occurrence) == set(stage)
    assert len(stage) == (29*t if local else 19*t+3)
    if local:
        assert max(occurrence.values()) <= 12*8
        assert max(Counter(stage.values()).values()) <= 41
        for u in clauses:
            positions = [stage[v] for v, _ in u]
            assert max(positions)-min(positions) <= 1
    for seed in (2, Fraction(1, 3)):
        identity(assemble(weights(t, seed)))

    if t <= 5:
        visible = {u: j for j in inc for u, _ in exposed(j)}
        for i, row in enumerate(table):
            for m, *orientations in product(PM, repeat=len(row)+1):
                x = {"D": m}
                for v, ids in subtree.items():
                    x[v], x[ref(v)] = (-m if i in ids else m), m
                a = dict(zip(row, orientations))
                for k, j in enumerate(inc):
                    x["A"+j] = a.get(j, m)
                    x["B"+j] = -a[j] if j in a else m
                    x["D"+j] = (-1)**k
                assert sorted(visible[u] for u in allowed if u <= x.items()) == sorted(row)

    def repair(i, j):
        assert i in inc[j] and len(inc[j]) == 2
        v, z = leaves[i], outputs[j]
        n = ref(z)
        terms = edge(v, ref(v), n)
        for s in PM:
            middle = cubes((n, v, z), (s, -s, s))
            assert middle in allowed
            terms.append((middle, 1))
            guard = cubes((n, v), (s, -s))
            for u, w in exposed(j) + scaled(rebind(copy(j, z), n), -1):
                if (n, -s) not in u:
                    terms.append((u | guard, w))
        for u, _ in terms:
            assert len(u) == len(dict(u)) <= 5
            assert any(c <= u for c in allowed)
        return terms

    direct = common + [term for i, row in enumerate(table)
                       for term in repair(i, next(j for j in row if len(inc[j]) == 2))]
    identity(direct)
    for q in spacings:
        w = {"a0": 0}
        fixes = []
        for k in range(t):
            a = w[f"a{k}"]
            w[f"b{k}"], w[f"c{k}"] = a, 1-a
            w[f"a{k+1}"] = 1-2*a
            if (k+1) % q == 0 and k+1 < t:
                fixes.extend(scaled(repair(3*k+2, f"b{k}"), 1-2*a))
                w[f"a{k+1}"] = 0
        terms = assemble(w) + fixes
        identity(terms)
        assert max(abs(c) for u, c in terms) <= 2**q
        merged = Counter()
        for u, c in terms:
            merged[u] += c
        touched = {(name[1:], sign) for u, c in merged.items() if c and len(u) == 5
                   for name, sign in u if name.startswith("D") and name != "D"}
        assert touched == {(f"b{k-1}", s) for k in range(q, t, q) for s in PM}
        if t == 64 and q == 6:
            print("local", local, "t", t, "b=6 q=6 mass", mass(terms, 6),
                  "indices", len(touched)//2, "max occurrences at b=1",
                  max(occurrence.values()))


if __name__ == "__main__":
    for variant in (False, True):
        for length in range(1, 13):
            verify(length, variant, range(1, length+1))
        verify(64, variant, [1, 6, 64])
    print("Both variants passed, 162 reset expansions plus base proofs and direct escapes.")
