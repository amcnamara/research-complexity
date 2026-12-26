"""Symmetrized pruning and an exact end-to-end test of the character cutoff."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import factorial

from chains import (EMPTY, clean, cycle, evaluate, inc, orientations, star, transfer)


@cache
def deficit(s):
    """Recursive list for F(s). Permuting a child is unnecessary."""
    if len(s) < 3:
        return Counter()
    if len(s) == 3:
        return Counter({e: 1 for e in orientations(s) if cycle(e)})
    q = (len(s)+1)//2
    a, b = s[:q], s[q:]
    out = deficit(b).copy()
    for i in a:
        st = star(i, a)
        for x, sign in ((deficit(b+(i,)), 1), (deficit(b), -1)):
            for e, c in x.items():
                out[e | st] += sign*c
    for j in b:
        for e, c in deficit(a+(j,)).items():
            out[e | star(j, b)] += c
    return clean(out)


@cache
def prune(w):
    """Return scalar and triangle sum. Apply one common symmetrization after."""
    if not w:
        return Fraction(1), Counter()
    parent = {b: a for a, b in w}
    assert len(parent) == len(w)
    centers = {a for a, _ in w}
    j = min(a for a in centers if not any(b in centers for v, b in w if v == a))
    block = tuple(sorted({j} | {b for a, b in w if a == j}))
    rest = w - star(j, block)
    if j in parent:
        i = parent[j]
        rest = rest - {(i, j)}
        merged = rest | star(i, block)
        change = deficit(block+(i,)).copy()
        inc(change, deficit(block), -1)
    else:
        merged = rest
        change = Counter({e: -c for e, c in deficit(block).items()})
    assert len({a for a, _ in merged}) < len(centers)
    scale = Fraction(1, len(block))
    constant, prev = prune(merged)
    out = Counter()
    inc(out, prev, scale)
    for e, c in change.items():
        out[e | rest] += c*scale
    out = clean(out)
    assert all(cycle(e) and len(e) <= len(w)+1 for e in out)
    return scale*constant, out


def rename(e, order):
    return frozenset((order[a], order[b]) for a, b in e)


def forests(v):
    for parents in product(*[[a for a in v if a != b]+[None] for b in v]):
        remaining = set(v)
        while remaining:
            new = {i for i in remaining if parents[i] in remaining}
            if len(new) == len(remaining):
                break
            remaining = new
        if not remaining:
            yield frozenset((a, b) for b, a in enumerate(parents) if a is not None)


def audit(n):
    labels = tuple(range(n))
    orders = tuple(permutations(labels))
    cube = tuple(orientations(labels))
    seen = set()
    reps = []
    for x in cube:
        if x not in seen:
            reps.append(x)
            seen.update(rename(x, order) for order in orders)

    @cache
    def orbit(e):
        return tuple(sum(rename(e, o) <= x for o in orders) for x in reps)

    for x in cube:
        assert evaluate(deficit(labels), x) == int(len({b for _, b in x}) == n)

    total = 0
    for e in forests(labels):
        const, result = prune(e)
        expected = [factorial(n)*const]*len(reps)
        for f, c in result.items():
            for j, value in enumerate(orbit(f)):
                expected[j] += c*value
        assert tuple(expected) == orbit(e)
        total += 1
    assert total == (n+1)**(n-1)
    print("order", n, "forests", total, "tournament orbits", len(reps))
    return labels, cube, orders


def complete(labels, cube, orders):
    # Append a true zero via two refinements across rows and a free comparison.
    j = frozenset({(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (0, 4), (4, 1)})
    f = deficit(labels).copy()
    f[j] -= 5
    f[j | {(3, 4)}] += 5
    f[j | {(4, 3)}] += 5
    for k in (1, 2):
        total = Counter()
        constants = Counter()
        for w, weight in f.items():
            scalar = 0
            for e, c in transfer(labels, w, k).items():
                z, extra = prune(e)
                scalar += z*c
                inc(total, extra, c*weight)
            constants[scalar] += weight
        assert sum(z*w for z, w in constants.items()) == 0
        if k == 1:
            assert any(z != 0 for z in constants)
        sym = Counter()
        for e, c in clean(total).items():
            for o in orders:
                sym[rename(e, o)] += c/len(orders)
        sym = clean(sym)
        assert all(cycle(e) and len(e) <= len(labels) for e in sym)
        for x in cube:
            assert evaluate(sym, x) == evaluate(f, x)
        print("cutoff", k, "scalar values", sorted(constants),
              "symmetrized support", len(sym), "mass", sum(map(abs, sym.values())))


if __name__ == "__main__":
    for size in (2, 3, 4):
        audit(size)
    complete(*audit(5))
