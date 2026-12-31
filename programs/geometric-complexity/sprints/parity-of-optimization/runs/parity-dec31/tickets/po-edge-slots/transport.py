"""Exact event replay on the fixed four-maximum diagram of triangle.py.

The chart has two variables. No graph or instance input. Large fixed
multiples abbreviate linear addition chains, as in the pinned replay.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import sys

from triangle import (FACES, TRI, cycle, diff, dot, normals, plus, primitive,
                      residue, steps, vertex, winners)

parent = Path(__file__).resolve().parents[1] / "po-edge"
digest = "52a58c2c455067feda54b8ecc1017d807afdab5dd04b126ace1f4f005a1d33b1"
assert sha256((parent / "replay.py").read_bytes()).hexdigest() == digest
sys.path.insert(0, str(parent))
from replay import Jet, Pair, O, ZERO, high, low, top, clip, absolute, counts

# Every formal coefficient in the chart is at most 3.
B = 16
T = B**3
V, W = (1, T), (1, T**2)
H, J = 1 + 2*B*T, 1 + 2*B*T**2
K = 12*H+1
ALPHA = tuple(T**(4*i) for i in range(4))
M = 8*max(ALPHA)*J**2
SIGNS = (-1, 1)
AXES = ((1, 0), (0, 1))


def scale(c, t):
    return c*t[0], c*t[1]


def jets(w, e):
    return [Jet(x, y, y) for x, y in zip(w, e, strict=True)]


def chart(x, y, guard):
    # Physical maxima are U, T, V and the root, in this order.
    gaps, physical = [], []
    def comparison(l, r):
        h = high(l, r, sample=False if guard else None)
        gaps.append(l-r)
        physical.append((l.p+r.n, r.p+l.n, h.p, h.n))
        return h
    u = comparison(O, x.scale(3)+y.scale(2))
    t = comparison(x.scale(2)+y.scale(3), x)
    z = comparison(t, y)
    return comparison(u, z), physical, gaps


def radius(x, y):
    # The three signed probes of the published guard. Check Z against
    # explicit frozen minors independently, even for an inactive T.
    x, y = Pair(x.scale(2)), Pair(y.scale(2))
    gaps = chart(x, y, True)[2]
    q = [g.scale(3) for g in gaps]
    cap = high(absolute(x), absolute(y)).scale(8)
    out = O
    for r in [cap, *(absolute(g) for g in gaps)]:
        c, cut, read = r, [], []
        for a in q:
            v = absolute(a)
            c = low(c, high(O, high(r-v, v-r.scale(2))))
            cut.append(high(O, a-r).scale(M))
            read.append(high(O, r.scale(2)-v).scale(M))

        def probe(a, b):
            h = a.scale(3)+b.scale(2)
            f = a+b.scale(3)
            u = h+clip(cut[0], -h)
            t = a+clip(cut[1], f)
            z = b+clip(cut[2], t-b)
            return [clip(k, s) for k, s in zip(read, (-h, f, t-b, u-z), strict=True)]

        def weighted(p):
            obs = probe(r.scale(p[0]), r.scale(p[1]))
            return sum((a.scale(b) for a, b in zip(obs, ALPHA, strict=True)), O)

        i, j = weighted(V), weighted(W)
        z = sum((absolute(a) for a in probe(i-j, i.scale(W[1])-j.scale(V[1]))), O)
        trial = high(O, low(c, r-z))
        out = high(out, trial)
        d = r.net().value
        if c.net().value > 0:
            vals = [e.net().value for e in q]
            left = [s > 2*d for s in vals]
            h = (0, 0) if left[0] else (3, 2)
            t = (2, 3) if left[1] else (1, 0)
            v = t if left[2] else (0, 1)
            rows = ((-3, -2), (1, 3), diff(t, (0, 1)), diff(h, v))
            small = [p for p, g in zip(rows, vals, strict=True) if abs(g) < d]
            rank2 = any(a*d1 != b*c1 for (a,b), (c1,d1) in combinations(small, 2))
            assert (z.net().value >= d) == rank2
            assert trial.net().value == (0 if rank2 else c.net().value)
            counts["rank two" if rank2 else "rank at most one"] += 1
        else:
            assert trial.net().value == 0
    return out


def inverse(w, sign, k):
    # Candidate from the one-sided jet. The full identity is then checked.
    r = radius(*jets(w, scale(-sign, V))).net()
    assert r.value > 0 and abs(r.hi) <= 10*H
    u = primitive(diff(scale(k-r.hi, w), scale(sign*r.value, V)))
    h = radius(*jets(u, V)).net()
    assert h.value > 0 and max(abs(h.lo), abs(h.hi)) <= 10*H
    assert primitive(plus(scale(k, u), scale(sign*h.value, V))) == w
    return u


def replay(w, e):
    x, y = jets(w, e)
    rho = radius(x, y)
    samples, table = {}, {}
    for sign, k in product(SIGNS, (K, K+1)):
        a = rho if sign == 1 else -rho
        p, gates, _ = chart(Pair(x.scale(k))+a, Pair(y.scale(k))+a.scale(T), False)
        samples[sign, k] = p
        for g, (l, r, pos, neg) in enumerate(gates):
            assert neg.lo % 2 == neg.hi % 2 == 0
            if k == K:
                table[sign, g] = (l, r, pos)
            else:
                assert all(t.lo % 2 == t.hi % 2 == 0 for t in (l, r, pos))
    s, t = (samples[i, K+1]-samples[i, K] for i in SIGNS)
    pad = s.n+t.n
    l, r = s.p+t.n+pad, t.p+s.n+pad
    root = top(l, r)
    old = top(top(x, y), ZERO)+top(ZERO, x+y).scale(2)
    assert root == old+pad.scale(2)
    table[0, 0] = (l, r, root)
    return table, rho.net().value


def odd_table(w):
    # A gradient changes modulo two iff some coordinate changes.
    a, b = (replay(w, e) for e in AXES)
    assert a[1] == b[1]
    def bit(t, u):
        return bool(t.jump() % 2 or u.jump() % 2)
    bits = {g: tuple(bit(t, u) for t, u in zip(a[0][g], b[0][g], strict=True))
            for g in a[0]}
    return bits, a[1], a[0][0, 0], b[0][0, 0]


def rank(rows):
    span = {frozenset()}
    for r in rows:
        span |= {x ^ r for x in span}
    return len(span).bit_length()-1


def test():
    counts.clear()
    rays = cycle(normals(FACES[-1]))
    events = {}
    old = {i: set() for i in range(3)}
    old_edges = {i: set() for i in range(4)}
    for w, l, r in steps(rays):
        a, b = winners(l), winners(r)
        row = frozenset(i for i in range(4) if residue(a[i]) != residue(b[i]))
        events[w] = row
        if a[4] == b[4] and row:
            old[residue(a[4])].add(row)
        if 1 in row:
            old_edges[2].update(row & {1})
        if row & {0, 2}:
            old_edges[3].update(row - {3})
    pulls = {}
    for w, sign, k in product(rays, SIGNS, (K, K+1)):
        u = inverse(w, sign, k)
        assert u not in pulls and u not in events
        pulls[u] = (w, sign, k)
    refined = cycle([*rays, *pulls])
    root = (0, 0)
    fixed = {(-1, 3), (1, 3)}
    edges = {key: set() for key in [root, *product(SIGNS, range(4))]}
    new, hidden = ({i: set() for i in old} for _ in range(2))
    ntests = Counter()
    strict_agreement = 0
    for u, l, r in steps(refined):
        bits, _, (lu, ru, _), _ = odd_table(u)
        row = frozenset(g for g, t in bits.items() if t[2])
        predicted = set()
        if u in events and 3 in events[u]:
            predicted.add(root)
        if u in pulls:
            w, sign, k = pulls[u]
            if k == K:
                predicted.update((sign, i) for i in events[w])
        assert row == predicted
        if row:
            assert lu.value == ru.value
        for (s, i), (a, b, _) in bits.items():
            if a or b:
                edges[s, i].update((z, j) for z, j in row
                                   if (s == 0 and z != 0) or (s == z and j < i))
        if row and root not in row:
            x = residue(vertex(TRI, u))
            new[x].add(row)
            if any(bits[root][:2]):
                assert len(row) == 1 and row <= fixed
                ntests[x] += 1
            else:
                hidden[x].add(row)
        sides = []
        for point in (l, r):
            table, h, xaxis, yaxis = odd_table(point)
            assert not any(any(t) for t in table.values())
            labels = [residue(vertex(TRI, plus(scale(K, point), scale(s*h, V))))
                      for s in SIGNS]
            actual = [residue((a.hi, b.hi)) for a,b in zip(xaxis,yaxis, strict=True)]
            winner = residue(vertex(TRI, point))
            assert actual[:2] == labels and actual[2] == winner and winner in labels
            values = [a.value for a in xaxis]
            if labels[0] == labels[1] and values[0] != values[1]:
                strict_agreement += 1
            sides.append(values)
            if row and not any(bits[root][:2]) and root not in row:
                assert labels == [winner, winner]
        if any(bits[root][:2]):
            assert bits[root][0] != bits[root][1]
            i = bits[root][:2].index(True)
            assert sorted(s[i] < s[2] for s in sides) == [False, True]
            assert all(s[1-i] == s[2] for s in sides)
    assert edges[root] == fixed
    for s, i in product(SIGNS, range(4)):
        assert edges[s, i] == {(s, j) for j in old_edges[i]}
    for x in old:
        copies = {frozenset((s, j) for j in row) for s in SIGNS for row in old[x]}
        units = {frozenset({(s, 3)}) for s in SIGNS
                 if any(s*dot(diff(y, TRI[x]), V) > 0 for y in TRI)}
        assert hidden[x] == copies and new[x] == copies | units and ntests[x] == 2
        assert rank(new[x]) == 2*rank(old[x])+len(units)
        print("sector", x, "old, hidden, all ranks", rank(old[x]), rank(hidden[x]), rank(new[x]))
    assert counts["rank two"] and counts["rank at most one"] and strict_agreement
    print("strict choice with equal residues, incidences", strict_agreement)
    print("rays", len(rays), "inverse rays", len(pulls), "tests", sum(ntests.values()))
    print("root labels", sorted(edges[root]), "diagnostics", dict(sorted(counts.items())))


if __name__ == "__main__":
    test()
