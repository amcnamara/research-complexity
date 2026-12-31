"""Check only the fixed invalid incidence example in the published comparison.

All prices are explicit certificates. No target value oracle or graph search.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import comb
import sys

from replay import det, rank

# Keep the ticket-local selectors.py out of the standard-library import.
if not sys.flags.safe_path:
    sys.path.pop(0)
from subprocess import check_output

PIN = "6d6c5111c788ef75d30b127954a869a76b61ddce"
OTHER = ("programs/geometric-complexity/sprints/parity-of-optimization/"
         "runs/parity-dec31/tickets/po-escape/incidence.py")
SOURCE = check_output(["git", "show", f"{PIN}:{OTHER}"])
if sha256(SOURCE).hexdigest() != "f120aec4820c0151403f09aebcc849c266514ac6b583c0d1c4fc4c416db39cd6":
    raise RuntimeError("published comparator bytes changed")
published = {"__name__": "pinned_escape"}
exec(compile(SOURCE, OTHER, "exec"), published)
word = published["word"]
dot = published["dot"]


def contact(x, y):
    n = len(x)
    h = next(i for i in range(n) if x[i] != y[i])
    l = x.index(1)
    assert h != l and x[h] == 0 and y[h] == 1
    w = published["certificate"](x, y)
    a = dot(w, word(x))
    q = int(h == 0)
    j = (1-x[q])*w[q]
    z = w[n:2*n]
    t = w[2*n]
    m = min([t] + [abs(v+s*t) for v in z for s in (-1, 0, 1)])
    big = 1 << (32*(n+1)-1).bit_length()
    u = m*big
    num = 8*big*j - 2*u
    assert (num > 0) == (j > 0) and num
    den = 8*big + (1 if num > 0 else -1)
    w2 = [v*den for v in w]
    shift = num - den*a
    assert shift > 0
    w2[l] += shift
    w2[h] -= (y[l]-x[l])*shift
    assert dot(w2, word(x)) == dot(w2, word(y)) == num
    assert (1-x[q])*w2[q] == j*den
    assert max(map(abs, w2)) < u*den
    assert 2*(4*big*(j*den-num) - u*den) == abs(num)
    return tuple(w2), h, l


def published_terms(gates, out, w, delta, h, l):
    """Propagate all tied formal terms at the one specified price."""
    d = len(w)
    value = [0, *w]
    terms = [{tuple(int(j == i+1) for i in range(d))} for j in range(d+1)]
    first = None
    reached = [()]*(d+1)
    for op, i, j in gates:
        if op == "+":
            value.append(value[i] + value[j])
            reached.append((i, j))
            cell = {published["plus"](p, q) for p in terms[i] for q in terms[j]}
        else:
            assert op == "max"
            value.append(max(value[i], value[j]))
            reached.append((i, j) if value[i] == value[j] else
                           ((i,) if value[i] > value[j] else (j,)))
            if value[i] == value[j]:
                cell = terms[i] | terms[j]
            else:
                cell = terms[i] if value[i] > value[j] else terms[j]
        assert 0 < len(cell) <= 128
        if first is None and len(cell) > 1:
            p = next(iter(cell))
            if any(any(q[r]-p[r] != (q[h]-p[h])*delta[r] for r in range(d))
                   for q in cell):
                assert op == "max" and value[i] == value[j]
                first = len(terms)
                pts = polygon(cell, h, l)
                assert sum(a[h]*b[l]-a[l]*b[h]
                           for a, b in zip(pts, pts[1:]+pts[:1], strict=True)) % 2
        elif first is not None:
            assert op == "+" or value[i] != value[j]
        terms.append(cell)
    assert all(dot(w, p) == value[out] for p in terms[out])
    live = {out}
    for gate in reversed(range(d+1, out+1)):
        if gate in live:
            live.update(reached[gate])
    assert first in live
    return terms[out], first


def polygon(terms, h, l):
    # The chosen two-axis projection is injective on the exposed plane.
    def cross(u, v, w):
        return (v[h]-u[h])*(w[l]-u[l]) - (v[l]-u[l])*(w[h]-u[h])
    a, b, c = next(t for t in combinations(terms, 3) if cross(*t))
    for p in terms:
        for j in range(len(a)):
            assert det([[v[t]-a[t] for t in (h, l, j)] for v in (b, c, p)]) == 0
    points = sorted(terms, key=lambda p: (p[h], p[l]))
    def chain(seq):
        path = []
        for p in seq:
            while len(path) > 1 and cross(path[-2], path[-1], p) <= 0:
                path.pop()
            path.append(p)
        return path[:-1]
    return chain(points) + chain(points[::-1])


def residue(p):
    return sum((x % 2) << i for i, x in enumerate(p))


def check(n):
    gates, _, out = published["example"](n)
    words = list(product(range(2), repeat=n))
    labels = [residue(word(x)) for x in words]
    targets = {a ^ b for a, b in combinations(labels, 2)}
    assert len(targets) == comb(2**n, 2)
    ix = {c: i for i, c in enumerate(sorted(targets))}
    rows = []
    cases = Counter()
    starts = Counter()
    for x, y in combinations(words[1:], 2):
        w, h, l = contact(x, y)
        delta = published["diff"](word(y), word(x))
        terms, first = published_terms(gates, out, w, delta, h, l)
        starts[first] += 1
        poly = polygon(terms, h, l)
        a, b = residue(word(x)), residue(word(y))
        assert set(map(residue, poly)) == {0, a, b}
        edges = list(zip(poly, poly[1:] + poly[:1], strict=True))
        parities = Counter(residue(p) ^ residue(q) for p, q in edges)
        colors = {v for v in parities if v and parities[v] % 2}
        assert colors == {a, b, a ^ b}
        rows.append(sum(1 << ix[c] for c in colors))
        for i, j in combinations(range(len(w)), 2):
            area = sum(p[i]*q[j]-p[j]*q[i] for p, q in edges) % 2
            pred = (word(x)[i]*word(y)[j]-word(x)[j]*word(y)[i]) % 2
            assert area == pred
        cases[len(poly)] += 1
    assert rank(rows) == len(rows) == comb(2**n - 1, 2)
    assert len(starts) <= 2
    print("introducing wire counts", dict(starts))
    print(f"n={n} gates={len(gates)} cycle rank={rank(rows)} polygon sizes={dict(cases)}")


if __name__ == "__main__":
    for length in (4, 5):
        check(length)
