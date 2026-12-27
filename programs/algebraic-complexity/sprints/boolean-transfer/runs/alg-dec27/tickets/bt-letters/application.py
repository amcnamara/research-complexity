"""Exact consequences of the joint comparison. Run beside joint.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm
from random import Random

from joint import block, project, row_split, twice
from products import check, image, parity


def front(cols, mass):
    """One complete block with identity projections of the two-bit letters."""
    n = len(cols[0])
    t = 256
    Q = 64*n*n
    total = sum(mass)
    scale = 16*Q*Q*total*t
    hashes = [(a, w*scale//(total*t)) for a, w in zip(cols, mass) for _ in range(t) if w]
    terms, _ = block(hashes, scale, Q, Random(907))
    for a, w in zip(cols, mass):
        unit = w*scale//total
        states = [(parity(x), image(a, x)) for x in range(1 << n)]

        def excess(s, t):
            if s[0] != t[0]:
                return unit * (s[1] == t[1])
            return unit//2 * (s[1] != t[1])

        row_split(terms, states, excess)
    check(terms, n, lambda x, y: scale*(x ^ y).bit_count()
          - sum(w*scale//total*bool(image(a, x ^ y)) for a, w in zip(cols, mass)))
    return terms, scale


def sharp_coverage():
    # Three projections retain two of three bits. Each nonzero basis
    # vector attains the threshold 2/3. Duplicating a projection can fail.
    good = [(1, 2), (1, 4), (2, 4)]
    bad = [(1, 2), (1, 2), (2, 4)]
    def gap(projections, p, a):
        return sum(twice((p << 2) | project(h, a)) for h in projections)-6*(a != 0)
    assert all(gap(good, p, a) >= 0 for p in (0, 1) for a in range(8))
    assert [a for a in range(1, 8) if gap(good, 0, a) == 0] == [1, 2, 4]
    assert gap(bad, 0, 4) == -3
    # Uniform four-symbol letters force mass at least 3/2 even for
    # arbitrary single-bit cuts. Test all 16 cuts on the alphabet.
    cuts = [sum(((u >> i) ^ (u >> j)) & 1 for i, j in product(range(4), repeat=2))
            for u in range(16)]
    assert max(cuts) == 8 and sum(i != j for i, j in product(range(4), repeat=2)) == 12
    print("sharp 2/3 detection, failed repeated projection, all 16 bit cuts")


def gate_test():
    n = 5
    words = range(1 << n)
    cols = [(1, 2, 3, 2, 1), (2, 2, 1, 3, 3), (1, 3, 3, 1, 2)]
    idx = range(len(cols))
    table = [
        [(0, 1, -2, 2), (0, 0, 0, 0), (1, 0, 0, -1)],
        [(0, 2, -2, 0), (2, 0, 2, -2), (0, 0, 0, 0)],
        [(2, 0, -1, 1), (0, 0, 0, 0), (-1, 0, 3, 1)],
        [(0, 0, 0, 0), (1, -2, 1, 0), (0, 1, 0, -1)]]
    edges = [[], [4], [-4, 2], [2, -1, 3]]
    threshold = [1, 3, 1, 2]
    gates = range(len(edges))
    z, scores, gap = [], [], []
    symbols = [[image(c, x) for x in words] for c in cols]
    for h in gates:
        vals = [sum(table[h][i][symbols[i][x]] for i in idx)
                + sum(w*z[g][x] for g, w in enumerate(edges[h])) for x in words]
        flags = [int(v >= threshold[h]) for v in vals]
        assert set(flags) == {0, 1}
        gap.append(min(v for v, e in zip(vals, flags) if e)
                   - max(v for v, e in zip(vals, flags) if not e))
        z.append(flags)
        scores.append(vals)
    goal = [0, 0, 0, 1]
    lam = [F(0) for _ in gates]
    for h in reversed(gates):
        lam[h] = (F(goal[h]) + sum(lam[j]*abs(edges[j][h]) for j in gates if j > h))/gap[h]
    cost = [sum(lam[h]*(max(table[h][i])-min(table[h][i])) for h in gates) for i in idx]
    T = sum(cost)
    terms = []
    for i in idx:
        for v in range(4):
            left = [cost[i]/2*(a != v)
                    - sum(lam[h]*(z[h][x]-F(1, 2))*(table[h][i][a]-table[h][i][v])
                          for h in gates) for x, a in enumerate(symbols[i])]
            right = [int(a == v) for a in symbols[i]]
            terms.extend(((left, right), (right, left)))
    for h in gates:
        vals = [lam[h]*scores[h][x] - sum(lam[j]*edges[j][h]*z[j][x]
                                          for j in gates if j > h) for x in words]
        c = max(v for v, e in zip(vals, z[h]) if not e)
        slack = [v-c-goal[h] if e else c-v for v, e in zip(vals, z[h])]
        assert min(slack) >= 0
        for state in (0, 1):
            left = [v*(e == state) for v, e in zip(slack, z[h])]
            right = [int(e != state) for e in z[h]]
            terms.extend(((left, right), (right, left)))
    assert len(terms) == 2*4*len(cols) + 4*len(edges)
    check(terms, n, lambda x, y: sum(w*bool(image(a, x ^ y)) for w, a in zip(cost, cols))
          - (z[-1][x] ^ z[-1][y]))
    den = lcm(*(v.denominator for v in cost))
    extra, scale = front(cols, [int(w*den) for w in cost])
    # Keep the integer front as is. Rescale the terminal product.
    full = extra + [([v*scale/T for v in u], w) for u, w in terms]
    pairs = check(full, n, lambda x, y: scale*((x ^ y).bit_count()-(z[-1][x] ^ z[-1][y])/T))
    yes = sum(z[-1])
    print(f"gaps={gap} T={T}, lookup and gate terms={len(terms)}, "
          f"full pairs={pairs}, opposite cut={yes*(len(words)-yes)}")


def quantize():
    n = 4
    cols = [(1, 2, 3, 1), (2, 3, 2, 1), (3, 1, 1, 2), (2, 1, 3, 3)]
    terms, scale = front(cols, [1]*n)
    r = len(terms)
    k = (4*n*r*(n+1)-1).bit_length()
    unit = 1 << k
    values = [0]*(1 << n)
    for u, v in terms:
        peak = max(u)
        if not peak:
            continue
        col = (unit*peak*v[0])//scale
        assert col <= n*unit
        for x, a in enumerate(u):
            values[x] += (unit*a//peak)*col
    for x, approx in enumerate(values):
        exact = sum(bool(image(c, x)) for c in cols)
        estimate = n*(F(x.bit_count())-F(approx, unit*unit))
        assert abs(estimate-exact) < F(1, 2) and round(estimate) == exact
    print(f"one-column recovery r={r} bits after point={k}, all {1 << n} inputs")


def counting():
    n = 3
    counts = Counter()
    for flat in product(range(1, 4), repeat=n*n):
        cols = [flat[i:i+n] for i in range(0, n*n, n)]
        vals = tuple(sum(bool(image(a, x)) for a in cols) for x in range(1 << n))
        counts[vals] += 1
        masks = Counter(sum(parity(u & v) << i for i, v in enumerate(a))
                        for a in cols for u in (1, 2, 3))
        for s in range(1, 1 << n):
            walsh = sum((1-2*parity(s & x))*v for x, v in enumerate(vals))
            assert walsh == -(1 << (n-2))*masks[s]
    assert sum(counts.values()) == 3**(n*n)
    print(f"scalar counts: lists={sum(counts.values())}, distinct={len(counts)}, "
          f"largest class={max(counts.values())}")


if __name__ == "__main__":
    sharp_coverage()
    gate_test()
    quantize()
    counting()
