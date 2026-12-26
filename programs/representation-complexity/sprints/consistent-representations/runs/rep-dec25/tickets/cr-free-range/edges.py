"""Edge budgets on subcubic trees and a nested two-bond square identity."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, log, floor, ceil
from random import Random

from lift import rule, pair
from slice import tree, split

rng = Random(675315)
phi = (1 + sqrt(5))/2
stats = dict(first=0, one=0, two=0, path=0, cases=0, lifted=0)


def branch(adj, scope, root, stop):
    seen, work = {root}, [(root, stop)]
    while work:
        v, p = work.pop()
        for w in adj[v]:
            if w != p and w in scope:
                work.append((w, v))
                seen.add(w)
    return seen


def centroid(adj, scope, marks):
    total = len(scope & marks)
    v = min(scope)
    while True:
        sides = [branch(adj, scope, u, v) for u in adj[v] if u in scope]
        sides.sort(key=lambda s: len(s & marks), reverse=True)
        if 2*len(sides[0] & marks) <= total:
            return sides
        v = next(w for w in adj[v] if w in sides[0])


def depth(adj, scope, marks, b, bond, spine):
    """Pair (height, maximum log order + 1), even charging empty leaves."""
    a = len(scope & marks)
    if a <= b:
        return 0, 2
    def down(s):
        return depth(adj, s, marks, b, bond, spine)
    def join(m, n):
        return 1+max(m[0], n[0]), bond*max(m[1], n[1])
    if spine:
        sites = sorted(v for v in scope if len(adj[v]) > 1)
        prefix, best = set(), None
        for v in sites[:-1]:
            prefix.add(v)
            prefix.update(w for w in adj[v] if w in scope and len(adj[w]) == 1)
            gap = abs(2*len(prefix & marks)-a)
            if best is None or gap < best[0]:
                best = gap, set(prefix)
        assert best and best[0] <= 3
        result = join(down(best[1]), down(scope-best[1]))
        stats["path"] += 1
    else:
        parts = centroid(adj, scope, marks)
        first = parts[0]
        x = len(first & marks)
        if phi**2*x >= a or a-x <= b:
            assert a-x <= b or (a-x-2)*phi <= a-2+1e-9
            result = join(down(first), down(scope-first))
            stats["one"] += 1
        else:
            second = parts[1]
            rest = scope-first-second
            assert 0 < len(second & marks) and rest
            assert (max(len(second & marks), len(rest & marks))-2)*phi**2 <= a-2+1e-9
            result = join(down(first), join(down(second), down(rest)))
            stats["two"] += 1
    base, slack = (2, 3) if spine else (phi, 2)
    assert result[0] <= 2+log((a-slack)/(b-slack), base)+1e-9
    assert result[1] <= 2*bond**result[0]
    return result


def counts():
    for mode, n in product(range(3), (7, 43, 161, 510)):
        ch = tree(n, mode)
        adj = {v: set(children) for v, children in ch.items()}
        for v in ch:
            for u in ch[v]:
                adj[u].add(v)
        for rate in (0, 9, 40, 100):
            marks = {v for v in adj if rng.randrange(100) < rate}
            for p, r in product(range(2 if mode == 0 else 1), (2, 3, 7)):
                c = log(r, 2 if p else phi)
                b = max(6, ceil(len(marks)**(c/(2*c+1))))
                t = floor(b**(1+1/c))
                pieces, cuts = split(ch, set(ch), marks, t)
                stats["first"] += len(cuts)
                for piece in pieces:
                    level, cost = depth(adj, piece, marks, b, r, p)
                    assert cost <= 2*r**2*4**c*b+1e-7
                stats["cases"] += 1


# Sparse rows. This test forms the actual paired-input matrices.
def leaf(a, b):
    return [{0: a, 1: b}, {0: -b, 1: a}]


def transpose(a):
    result = [dict() for _ in a]
    for i, row in enumerate(a):
        for j, x in row.items():
            result[j][i] = x
    return result


def shift(row, offset):
    return {offset+j: x for j, x in row.items()}


def repeat(a, times):
    return [shift(row, t*len(a)) for t in range(times) for row in a]


def plus(a, b):
    n = len(a)*len(b)
    x = [{j*len(b)+k: u for j, u in row.items()} for row in a for k in range(len(b))]
    y = repeat(b, len(a))
    top = [r | shift(s, n) for r, s in zip(x, y)]
    bottom = [{j: -u for j, u in s.items()} | shift(r, n)
              for r, s in zip(transpose(x), transpose(y))]
    return top + bottom


def times(a, b):
    n = max(len(a), len(b))
    a = repeat(a, n//len(a))
    b = repeat(b, n//len(b))
    out = []
    for row in a:
        v = {}
        for j, x in row.items():
            for k, y in b[j].items():
                if x and y:
                    v[k] = v.get(k, 0)+x*y
        out.append(v)
    return out


# Three terminals, sum over a pin i, then a pin j on the right child.
key = [(0, i) for i in range(2)]+[(1, i, j) for i, j in product(range(2), repeat=2)]
key += [(2, j) for j in range(2)]


def evaluate(x):
    return sum(x[0, i]*x[1, i, j]*x[2, j] for i, j in product(range(2), repeat=2))


def matrix(pairs):
    u = {a: leaf(*pairs[a]) for a in key}
    def right(i):
        return plus(*(times(u[1, i, j], u[2, j]) for j in range(2)))
    a = plus(*(times(u[0, i], right(i)) for i in range(2)))
    assert len(a) == 128
    return a


def arithmetic():
    for _ in range(16):
        rows = {a: (rng.randint(-7, 7), rng.randint(-7, 7)) for a in key}
        target = evaluate({a: x*x+y*y for a, (x, y) in rows.items()})
        m = matrix(rows)
        gram = times(transpose(m), m)
        assert all(row.get(j, 0) == (target if i == j else 0)
                   for i, row in enumerate(gram) for j in range(128))

    k = 3
    parts = {a: pair(k, F(2)**(7*i-30), [F(3, 5), F(1)][i % 2], i != 3)
             for i, a in enumerate(key)}
    target = evaluate({a: p[3] for a, p in parts.items()})
    result = 0
    for t, d in rule(k):
        for a in key:
            _, b, reserve, _ = parts[a]
            terms = [(w/k**2, z) for w, z in reserve]+[(F(64*k**4+t*t, k**2)+d, b)]
            for w, z in terms:
                assert w >= 0
                entries = {u: (x, t*y) if u[0] != a[0] else (z if u == a else 0, 0)
                           for u, (x, y, _, _) in parts.items()}
                result += w*sum(row.get(0, 0)**2 for row in matrix(entries))
                stats["lifted"] += 128
    assert result == target > 0


if __name__ == "__main__":
    counts()
    arithmetic()
    print("nested Gram identities", 16, stats)
