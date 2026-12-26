"""Check single-source repairs in the sparse board with reported occupancy.

The finite boards have the right degrees but no assumed boundary expansion.
Use exact integer sums of squared error on the entire input cube.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb, lcm
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ge-surplus-short'))
from prices import Board, pairs, square_error  # noqa: E402


def sets(xs):
    return (t for k in range(len(xs)+1) for t in combinations(xs, k))


def numerator(b, drop, plain):
    bad = set(b.rows[drop]) if drop is not None else set()
    for hole in b.holes:
        for t in pairs([x for x in hole if x not in bad]):
            yield 1, t
    for i, row in enumerate(b.rows):
        if i == drop:
            continue
        yield 1, tuple(-x for x in row)
        for t in pairs(row):
            yield -1, t
    for j, tree in enumerate(b.hole_trees):
        if j not in plain:
            assert not bad.intersection(tree.leaves)
            yield from tree.error()


def repair(b, drop, plain):
    bad = set(b.rows[drop]) if drop is not None else set()
    m = 2*b.n - (drop is not None)
    good = sorted(set(range(b.n)) - plain)
    old = list(numerator(b, drop, plain))
    assert len(old) <= 44*b.n
    result = defaultdict(Q)
    for occupied in sets(good):
        roots = tuple(b.hole_trees[j].root for j in occupied)
        a = m-len(plain)-len(occupied)
        for vacant in sets(sorted(plain)):
            h = len(occupied)+len(vacant)
            zeros = tuple(-x for j in vacant for x in b.holes[j] if x not in bad)
            c = Q((-1)**len(vacant), a*comb(a+h, h))
            for sign, term in old:
                w = frozenset((*term, *roots, *zeros))
                if not any(-x in w for x in w):
                    result[w] += sign*c
    return {w: c for w, c in result.items() if c}


def info(b, clause):
    p = {abs(x) for x in clause}
    leaves = set(range(1, 6*b.n+1))
    if p <= leaves:
        typ = ('row' if len(p) == 3 else 'within' if any(
            p <= set(row) for row in b.rows) else 'collision')
        i = next(k for k, row in enumerate(b.rows) if p.intersection(row))
        return typ, i, {j for j, col in enumerate(b.holes) if set(b.rows[i]).intersection(col)}
    j = next(k for k, t in enumerate(b.hole_trees) if p.intersection(t.gates))
    return 'gate', None, {j}


def projection(b, clause):
    """Images are constants or positive coordinates, with sign on each test."""
    typ, _, plain = info(b, clause)
    rows, cols, chosen = set(), set(), set()
    if typ == 'row':
        rows = {i for i, r in enumerate(b.rows) if set(r) == {-x for x in clause}}
    elif typ == 'gate':
        j, = plain
        cols.add(j)
        tree = b.hole_trees[j]
        if len(clause) == 2:
            leaf = clause[0]
            while leaf in tree.args:
                leaf = tree.args[leaf][0]
            chosen.add(leaf)
    else:
        chosen.update(clause)
        cols = {j for j, c in enumerate(b.holes) if chosen.intersection(c)}
    rows.update(i for i, r in enumerate(b.rows) if chosen.intersection(r))
    one = b.inputs+1
    img = {}
    for i, r in enumerate(b.rows):
        for x in r:
            img[x] = one if x in chosen else -one if i in rows else x
    for j in cols:
        for x in b.holes[j]:
            img[x] = one if x in chosen else -one
    expected = []
    for i, r in enumerate(b.rows):
        if i not in rows:
            live = [x for x in r if img[x] == x]
            assert live
            expected.append(tuple(-x for x in live))
            expected.extend(combinations(live, 2))
    for j, t in enumerate(b.hole_trees):
        live = [x for x in t.leaves if img[x] == x]
        if j not in cols:
            expected.extend(combinations(live, 2))
        for z in t.gates:
            a, c = (img[x] for x in t.args[z])
            if j in cols:
                img[z] = one if one in (a, c) else -one
                if typ == 'gate' and z == abs(clause[1 if len(clause) == 2 else 0]):
                    img[z] *= -1
            elif -one in (a, c):
                img[z] = c if a == -one else a
            else:
                img[z] = z
                expected.extend(((a, -z), (c, -z), (z, -a, -c)))
    actual = []
    for src in b.clauses:
        v = {img[abs(x)] * (1 if x > 0 else -1) for x in src}
        if src == clause:
            assert v == {one}
        elif -one not in v and not any(-x in v for x in v):
            actual.append(v - {one})
    assert Counter(map(frozenset, actual)) == Counter(map(frozenset, expected))


def malformed(b):
    # One lying root with no marks and all its descendants off.
    root = b.hole_trees[0].root
    truth = {root}

    def hit(t):
        return all((abs(x) in truth) == (x > 0) for x in t)

    def value(terms):
        return sum(c for c, t in terms if hit(t))

    assert value(b.numerator()) == 2*b.n-1
    assert value(numerator(b, None, {0})) == 2*b.n
    assert value((c, t) for t, c in repair(b, None, {0}).items()) == 1
    assert Q(2*b.n, 2*b.n-1) != 1
    # Omit an old row pair. Honest full-board roots can still be stale.
    truth.clear()
    truth.update(b.rows[0][:2])
    for tree in b.hole_trees:
        for z in tree.gates:
            if truth.intersection(tree.args[z]):
                truth.add(z)
    assert all(value(tree.error()) == 0 for tree in b.hole_trees)
    assert sum(t.root in truth for t in b.hole_trees) == 2
    m = 2*b.n-1
    plain = {j for j, col in enumerate(b.holes) if set(b.rows[0]).intersection(col)}
    assert value(numerator(b, 0, plain)) == m
    assert Q(m, m-2) != 1
    assert value((c, t) for t, c in repair(b, 0, plain).items()) == 1


def check(n):
    b = Board(n, True, True)
    malformed(b)
    types = Counter()
    cache = {}
    worst = Q(0)
    for src in b.clauses:
        projection(b, src)
        typ, drop, plain = info(b, src)
        key = drop, tuple(sorted(plain))
        if key not in cache:
            vec = repair(b, drop, plain)
            assert sum(map(abs, vec.values())) <= Q(44*n*2**len(plain), n-1)
            assert lcm(*range(1, 2*n+1)) % lcm(*(c.denominator for c in vec.values())) == 0
            square_error(b, vec)
            cache[key] = vec
        vec = cache[key]
        available = {frozenset(c) for c in b.clauses if c != src}
        # No term may rely exclusively on the missing source.
        for w in vec:
            assert any(t <= w for t in available)
        if n == 3 or types[typ] == 0:
            merged = defaultdict(Q)
            for w, c in vec.items():
                v = w.union(src)
                if all(-x not in v for x in v):
                    merged[v] += c
            worst = max(worst, sum(map(abs, merged.values())))
            # The vector has target the omitted violation. Add its complement
            # by a first mismatch solely for the exact error computation.
            for i, x in enumerate(src):
                merged[frozenset((*src[:i], -x))] += 1
            square_error(b, merged)
        types[typ] += 1
    print("n", n, "images and legal repairs", dict(types),
          "whole identities", len(cache), "max tested indicator mass", worst)


if __name__ == '__main__':
    for size in (3, 4):
        check(size)
