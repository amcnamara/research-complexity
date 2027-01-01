"""Exact controls on contact, extrapolation, and scaling. Fixed mixture prices only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def active_layers():
    # r=2. Every probability vector on the 15 label pairs occurs.
    # R=[0,e0-e1]. S=conv(R, e0-e1-3e2)+[-3,0]^15.
    # All combinations of the specified points are legitimate columns.
    d = 15
    rows = [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
            (F(0), F(0), F(1)), (F(0), F(0), F(0))]
    rows += [(F(i, 6), F(j, 6), F(6-i-j, 6)) for i in range(7)
             for j in range(7-i)]
    tiny = F(1, 10**32)
    rows += [(F(1, 2)-tiny, F(1, 2), tiny), (tiny, tiny, tiny)]
    scales = [1+tiny, F(3, 2), F(2), F(10**24)]
    checks = ties = losers = fails = 0
    for a, b, c in rows:
        w = [a, b, c] + [(1-a-b-c)/(d-3)]*(d-3)
        h = max(0, a-b)
        assert max(0, a-b, a-b-3*c) == h
        for bits in product([0, 1], repeat=3):
            for rest in [0, 1]:
                shift = sum(3*u*v for u, v in zip(w, bits+(rest,)*(d-3)))
                for old, outer, tau in product([0, a-b], [0, a-b, a-b-3*c-shift], scales):
                    u = 1/tau
                    true = h - (u*old+(1-u)*outer)
                    paid = tau*true-(h-old)
                    assert true >= 0 and paid == (tau-1)*(h-outer) >= 0
                    checks += 1
                    ties += (true == 0)
                    losers += (true > 0)
                    fails += (true < h-old)
    # A genuine vertex with failure of domination by its chosen match.
    # The dual certificate (1,2,-1,1,...,1) exposes the sum strictly.
    assert max(-1, -1+3) == 2 and -1+3 > 0 > -1
    for tau in scales:
        assert 0 < 1-1/tau < 1 and tau*(1-(1-1/tau)) == 1
    # Every direct translation is in the stated box.
    pairs = list(combinations(range(6), 2))
    for s, t, *v in product([0, 1], repeat=8):
        hits = [v[i]+v[j] for i, j in pairs]
        assert all(0 <= t*(1-s)+(s-t)*j+comb(j, 2) <= 3 for j in hits)
    assert ties and losers and fails
    return checks, ties, losers, fails


def gap(r):
    rng = Random(301+r)
    bank = list(range(2*r))
    u = r//2
    lo, hi = F(4, 3*u), F(3*r-4, 3*(2*r-u))
    edges = list(combinations(bank, 2))
    cap = 1024*r**3
    tested = 0
    for rep in range(45):
        masks = [set(rng.sample(range(3*r), r)) for _ in range(rep%10+1)]
        weights = [rng.randint(1, 35) for _ in masks]
        masks.append(set(range(2*r, 3*r)))
        weights.append(10**30 if rep % 2 else 0)
        if rep == 1:
            weights[0] = weights[1] = 0
        if rep == 2:
            masks = [set(range(r))]
            weights = [1]

        def prob(event):
            return F(sum(t for t, a in zip(weights, masks) if event(a)), sum(weights))

        p = [prob(lambda a: i in a) for i in bank]
        z = sum(p)/r
        w = [prob(lambda a: i in a and j in a) for i, j in edges]
        loss = sum(p)-2*sum(w)/(r-1)
        l = [v-lo*z for v in p]
        h = [v-hi*z for v in p]
        parts_q = [[v, -v] for v in l+h]
        parts_t = [[x, -x, y, -y] for x, y in zip(l, h)]
        for (i, j), v in zip(edges, w):
            t = [4*(a*l[i]+b*l[j]) for a, b in product([1, -1], repeat=2)]
            parts_t.append(t)
            parts_q.append(t+[v])
        top = 16*r*(loss+sum(map(max, parts_q)))
        other = z+16*r*sum(map(max, parts_t))
        assert top-other >= z
        span = 16*r*sum(max(t)-min(t) for t in parts_q)
        assert span <= cap*z
        assert top - z - 16*r*sum(map(min, parts_t)) <= cap*z
        for _ in range(3):
            q = 16*r*(loss+sum(rng.choice(t) for t in parts_q))
            t = z+16*r*sum(rng.choice(vals) for vals in parts_t)
            terms = (cap*(other-t), cap*(top-other)-span, span-(top-q))
            assert min(terms) >= 0 and sum(terms) == cap*(top-t)-(top-q)
            assert (top-t)/(8*cap) <= F(1, 8)
            tested += 1
    return tested


def joint_faces():
    square = [(0, 0), (-1, 0), (0, -1), (-1, -1)]
    inner = square[:-1]
    for v in [(1, 0), (0, 1), (-1, 0), (0, -1), (-1, -1)]:
        def value(points):
            return max(v[0]*a+v[1]*b for a, b in points)
        assert (value(inner) < value(square)) == (v == (-1, -1))


if __name__ == "__main__":
    joint_faces()
    print("entries, ties, losers, failures at unit scale", active_layers())
    print("sum-of-maxima checks", sum(gap(r) for r in [12, 13, 18, 24]))
