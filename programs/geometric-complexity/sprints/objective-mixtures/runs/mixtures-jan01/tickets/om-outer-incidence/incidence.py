"""Exact arithmetic on the tied directions and open-set extension in incidence.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, lcm

counts = Counter()


def rank_of_ties(rows):
    # Integer row operations on the tied generators only.
    basis = {}
    for row in rows:
        scale = lcm(*(x.denominator for x in row.values()))
        v = {i: int(scale*x) for i, x in row.items() if x}
        while v:
            j = min(v)
            if j not in basis:
                basis[j] = v
                break
            w = basis[j]
            v = {i: w[j]*v.get(i, 0)-v[j]*w.get(i, 0) for i in v.keys() | w.keys()}
            factor = gcd(*v.values())
            v = {i: x//factor for i, x in v.items() if x}
    return len(basis)


def sample(r, offset, phase):
    k, c = 3*r, comb(r, 2)
    edges = list(combinations(range(k), 2))
    d = len(edges)
    a = {(offset+i) % k for i in range(r)}
    bank = sorted(set(range(k))-a)
    u = r//2
    v = set(bank[phase:phase+u])
    groups = [bank[i:i+2] for i in range(0, len(bank), 2)]
    low, high = F(4*(r-1), 3*u*(2*r-u)), F((r-1)*(3*r-8), 3*(2*r-u)*(2*r-u-1))
    assert 0 < low < high
    q = F(c, comb(2*r, 2))
    tau = F(1, 2*c*comb(2*r, r))
    xi = F(1, 12*r*r)
    assert tau < q/2
    # Each alternating change is checked on actual r-masks with the four endpoint
    # labels removed before padding. Unchanged padding edges cancel in the sum.
    changes = Counter()
    C = Counter()
    for z, (g, h) in enumerate(combinations(groups, 2)):
        orient = (-1)**(phase + (z % (phase+2)))
        pad = sorted(set(bank)-set(g+h))[:r-2]
        for i, j in product(range(2), repeat=2):
            sign = orient*(-1)**(i+j)
            C[g[i], h[j]] = sign
            for e in combinations(sorted(pad+[g[i], h[j]]), 2):
                changes[e] += sign
        counts["four_edge_changes"] += 1
    assert changes == C and c*tau < F(1, comb(2*r, r))
    base = {e: int(set(e) <= a) for e in edges}
    b = {e: ((high, low, 0)[len(set(e) & v)]+xi*(q+tau*C[e])
             if set(e).isdisjoint(a) else 0) for e in edges}
    assert sum(b.values()) == c*(1+xi)
    top = high+xi*(q+tau)
    assert max(b.values()) == top
    def marginal(y, i):
        return F(sum(y[e] for e in edges if i in e), r-1)
    p = [marginal(b, i) for i in range(k)]
    singles = (F(4, 3*u)+xi/2, F(3*r-4, 3*(2*r-u))+xi/2)
    assert all(p[i] == (0 if i in a else singles[int(i not in v)]) for i in range(k))
    ratios = {F(1)}
    for x, t, s in product((0, low, high), (-1, 0, 1), singles):
        ratios.add((x+xi*(q+tau*t))/s)
    delta = F(1, 2**70)
    y = {e: base[e]+delta*b[e] for e in edges}
    V = v | {min(a)}
    assert sum(y.values())/c-sum(marginal(y, i) for i in V) + sum(
        y[e] for e in edges if set(e) <= V) < 0

    joint = []
    pure_tie = []
    tilted_tie = []
    theta = delta*top/(1+delta*(1+xi))
    for j, e in enumerate(edges):
        if not base[e]:
            pure_tie.append({j: 1})
            if not y[e]:
                joint.append({j: 1})
        if base[e]:
            assert y[e] > theta*(1+delta*(1+xi))
        else:
            assert y[e] <= theta*(1+delta*(1+xi))
            if y[e] == theta*(1+delta*(1+xi)):
                tilted_tie.append({l: int(l == j)-theta/c for l in range(d)})
        for i in e:
            for ratio in ratios:
                before = base[e]-ratio*(i in a)
                after = y[e]-ratio*((i in a)+delta*p[i])
                assert before*after >= 0
                counts["ratio_signs"] += 1
                if before == after == 0:
                    joint.append({l: int(l == j)-ratio/(r-1) for l, f in enumerate(edges)
                                  if i in f})
    assert rank_of_ties(joint) == d-2
    assert rank_of_ties(joint+pure_tie) == d-1
    assert rank_of_ties(joint+tilted_tie) == d-1
    counts["ridges"] += 1


def reserve():
    for r in range(3, 31):
        for m, s, t in product(range(3*r+1), (0, 1), (0, 1)):
            vals = [(s-t+j)*(s-t+j-1)//2 for j in range(r+1)]
            avg = F(sum(v*comb(m, j)*comb(3*r-m, r-j) for j, v in enumerate(vals)),
                    comb(3*r, r))
            assert avg == 0 or avg >= F(1, 84)
            counts["uniform_words"] += 1
    # A flat segment at the uniform mean on the fifteen pure price axes for r=2.
    mu = [F(1, 15)]*15
    delta = F(1, 84*3*15*4)
    q = [1, -1]+[0]*13
    for trial in (0, 1):
        for sign, t, endpoint, word in product((-1, 1), (0, F(1, 2**70), F(1, 2), 1),
                                              (0, 1), range(15)):
            v = [F(i == trial) for i in range(15)]
            e = [sign*delta*x for x in q]
            rho = [x+y for x, y in zip(mu, e)]
            w = [(1-t)*x+t*y for x, y in zip(v, rho)]
            H = max(0, w[0]-w[1])-(1-t)*max(0, v[0]-v[1])
            b = [(i == word)-endpoint*q[i] for i in range(15)]
            actual = w[word]+max(0, w[0]-w[1])-endpoint*(w[0]-w[1])
            old = v[word]+max(0, v[0]-v[1])-endpoint*(v[0]-v[1])
            parts = [(1-t)*old, H+15*t*4*delta, t*(mu[word]-30*4*delta)]
            for ei, bi in zip(e, b):
                parts.extend((t*(delta+ei)*(4+bi)/2, t*(delta-ei)*(4-bi)/2))
            assert min(parts) >= 0 and sum(parts) == actual
            counts["reserve_entries"] += 1


if __name__ == "__main__":
    for args in ((8, 0, 0), (8, 15, 1), (9, 6, 2), (12, 30, 3)):
        sample(*args)
    reserve()
    print(dict(counts))
