"""Explicit integer combinations of required names, with r=3 and fixed mass.
Run with python3 -B span.py. No parent code and no rank routine.
"""
from itertools import combinations

edges = list(combinations(range(9), 2))
masks = [frozenset(a) for a in combinations(range(9), 3)]


def add(*terms):
    """Sparse linear combination in raw bit coordinates."""
    out = {}
    for c, vector in terms:
        for key, a in vector.items():
            out[key] = out.get(key, 0) + c * a
    return {key: a for key, a in out.items() if a}


def name(w, m, law, edge=None, off=0):
    assert len(law) <= 2 and (not law or sum(law.values()) == m)
    assert all(a in masks and c > 0 for a, c in law.items())
    result = {}
    for e in edges:
        value = sum(c for a, c in law.items() if a.issuperset(e))
        n = off if e == edge else 0
        assert 0 <= n <= value + n < 2**w
        for side, t in enumerate((value + n, n)):
            for b in range(w):
                if t >> b & 1:
                    result[e, side, b] = 1
    return result


def check(w, m):
    pure = {a: name(w, m, {a: m}) for a in masks}
    digits = [b for b in range(w) if m >> b & 1]
    count = 0
    for e in edges:
        # Count triangle incidences with e, its two endpoints and the whole set.
        def coeff(a):
            return 42 * a.issuperset(e) - 7 * len(a.intersection(e)) + 2

        isolated = add(*((coeff(a), word) for a, word in pure.items()))
        assert isolated == {(e, 0, b): 210 for b in digits}
        a = next(a for a in masks if a.issuperset(e))
        b = next(a for a in masks if a.isdisjoint(e))
        law = {a: 1}
        if m > 1:
            law[b] = m - 1
        base = name(w, m, law)
        diagonal, residual = [], []
        for j in range(w):
            other = name(w, m, law, e, (1 << j) - 1)
            rel = add((1, other), (-1, base), *((-1, v) for v in diagonal),
                      *((1, v) for v in residual))
            target = add((1, {(e, 0, j): 1}), (-2**j, {(e, 0, 0): 1}))
            assert rel == target
            residual.append(rel)
            diagonal.append(name(w, m, {}, e, 1 << j))
        first = add((1, isolated), *((-210, residual[b]) for b in digits))
        scale = 210 * m
        for j in range(w):
            positive = add((scale, residual[j]), (2**j, first))
            negative = add((scale, diagonal[j]), (-1, positive))
            assert positive == {(e, 0, j): scale}
            assert negative == {(e, 1, j): scale}
            count += 2
    assert count == 2 * w * len(edges)
    return count


if __name__ == "__main__":
    totals = [sum(check(w, m) for m in range(1, 2**w)) for w in range(1, 5)]
    print("raw axis certificates by width", totals, "total", sum(totals))
