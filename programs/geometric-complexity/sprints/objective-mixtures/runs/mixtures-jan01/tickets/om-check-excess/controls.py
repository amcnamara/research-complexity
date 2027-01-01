"""Exact finite adverse cases for the three structural statements.

A law is stored as integer weights. Scaling a whole row by their sum
keeps the dimension tests integral. Each price has one representative.
"""
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, gcd


def rank(rows):
    """Fraction-free row reduction over Q, removing common factors."""
    pivots = {}
    for row in rows:
        x = list(row)
        for i in range(len(x)):
            if not x[i]:
                continue
            if i not in pivots:
                pivots[i] = x
                break
            y = pivots[i]
            g = gcd(x[i], y[i])
            a, b = y[i] // g, x[i] // g
            x = [a * u - b * v for u, v in zip(x, y)]
    return len(pivots)


def mono(x, e):
    i, j, k = e
    return int(x[i] == x[j] == x[k])


def tables(n):
    edges = list(combinations(range(n), 2))
    triples = list(combinations(range(n), 3))
    t = len(triples)
    d = len(edges)
    words = list(product((-1, 1), repeat=n))
    readings = {x: [mono(x, e) for e in triples] for x in words}

    def price(law):
        return tuple(sum(w for e, w in law.items() if i in e and j in e)
                     for i, j in edges)

    trade = [{(i, 2+j, 4+k): 1 for i, j, k in product(range(2), repeat=3)
              if (i+j+k) % 2 == a} for a in range(2)]
    assert trade[0].keys().isdisjoint(trade[1])
    assert price(trade[0]) == price(trade[1])
    for x in words:
        assert sum(mono(x, e) for e in trade[0]) == sum(mono(x, e) for e in trade[1])

    pos, neg, other = (0, 1, 4), (2, 3, 4), (0, 1, 5)
    crossing = {pos: 1, neg: 1}
    special = {pos: 1, other: 1}
    laws = [{e: 1} for e in triples] + [crossing, special, trade[0]]
    prices = [price(law) for law in laws]
    assert len(set(tuple(Fraction(a, sum(law.values())) for a in w)
                   for w, law in zip(prices, laws))) == len(laws)

    # The point uses just the triple entries. The segment adds the
    # two deficits at the endpoints 0 and e01 - e23.
    for segment in (False, True):
        columns = [(x, z) for x in words for z in range(1 + segment)]
        target = []
        base = []
        for law, w in zip(laws, prices):
            k = w[edges.index((0, 1))] - w[edges.index((2, 3))] if segment else 0
            h = max(0, k)
            if segment and law == crossing:
                assert h == 0 and k == 0  # pure contributions to h sum to one
            if segment and law == special:
                assert h == 2
            f = [law.get(e, 0) for e in triples]
            base.append(f + ([h, h-k] if segment else []))
            row = []
            for x, z in columns:
                actual = sum(mono(x, e) * a for e, a in law.items())
                # A column calculation using only edge prices.
                assert 4 * actual == sum(law.values()) + sum(
                    a*x[i]*x[j] for (i, j), a in zip(edges, w))
                row.append(actual + h - k*z)
            target.append(row)
        r = rank(zip(*target))
        assert r == d + segment
        cases = product((0, 1), repeat=2) if segment else [(0, 0)]
        for row_split, column_split in cases:
            F, G = [], []
            i = triples.index(pos)
            for f, law in zip(base, laws):
                v = f.copy()
                if row_split:
                    part = v[i] if law == special else 0
                    v[i] -= part
                    v.append(part)
                if column_split:
                    v.append(v[t])
                F.append(v)
            for x, z in columns:
                v = readings[x] + ([1-z, z] if segment else [])
                if row_split:
                    v.append(v[i])
                if column_split:
                    part = v[t] if min(x) == 1 else 0
                    v[t] -= part
                    v.append(part)
                G.append(v)
            b = t + 2*segment + row_split + column_split
            assert all(len(v) == b and min(v) >= 0 for v in F + G)
            for f, row in zip(F, target):
                nz = [(j, a) for j, a in enumerate(f) if a]
                assert row == [sum(a*g[j] for j, a in nz) for g in G]
            u, v = rank(F)-r, rank(G)-r
            assert (u, v) == (t-d+row_split, int(segment)+column_split)
            s = 2
            assert (s*s-s)**2 <= b*(u+3*s+1)
            assert (s*s-s)**2 <= b*(v+3*s)
            print("table n, segment, splits, b, rank, u, v", n, int(segment),
                  row_split, column_split, b, r, u, v)


def segment_lift():
    # [0,1] x [0,infinity) x R^2 projects by (x,y,p,q) -> x*(e01-e23).
    # The last two coordinates span the lineality.
    def slack(z):
        x, y, _, _ = z
        return x, 1-x, y

    origin = slack((0, 0, 0, 0))
    changes = [[a-b for a, b in zip(slack(z), origin)]
               for z in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]]
    assert rank(changes) == 2 and rank(changes[1:]) == 1
    assert not any(changes[2]+changes[3])
    tests = 0
    for k in (-2**80, -1, 0, 1, 2**83):
        dual = (max(0, -k), max(0, k), 0)
        for x, y, p, q in product((0, Fraction(1, 3), 1), (0, 2**64),
                                   (-7, 3), (-13, 17)):
            assert sum(a*b for a, b in zip(dual, slack((x, y, p, q)))) == max(0, k)-k*x
            tests += 1

    # Four pairs, one spare positive copy of the fourth bit. A tied
    # exposing law mixes 014 and 234. Every display keeps both winners.
    labels = (1, -1, 2, -2, 3, -3, 4, -4, 4)
    base = ((0, 1, 4), (2, 3, 4))
    assert all(any(-labels[i] == labels[j] for i, j in combinations(e, 2)) for e in base)
    displays = 0
    for a, b, c in combinations(range(4), 3):
        for i, j in product(range(2), repeat=2):
            rep = (2*a, 2*b+i, 2*c+j)
            assert len({abs(labels[l]) for l in rep}) == 3
            mass = 2**(7*displays+1)
            law = {base[0]: mass, base[1]: mass, rep: 1}
            k = sum(w * (int({0, 1} <= set(e))-int({2, 3} <= set(e)))
                    for e, w in law.items())
            assert k == 0 and len(law) == 3
            for bits in product((-1, 1), repeat=4):
                word = [bits[abs(i)-1] * (1 if i > 0 else -1) for i in labels]
                assert sum(w*mono(word, e) for e, w in law.items()) == mono(word, rep)
            displays += 1
    assert displays == 16
    # A different matching makes the original tie unstable. Bias a
    # positive tight law and perturb toward every tight triple separately.
    for d in range(2):
        vals = signs(2, d, (1, 2), (3, 4), 1)
        tight = [e for e in combinations(range(9), 3)
                 if any(vals[i] == -vals[j] for i, j in combinations(e, 2))]
        scores = [int({0, 1} <= set(e))-int({2, 3} <= set(e)) for e in tight]
        assert min(scores) == -1 and sum(scores) == 0 and max(scores) == 1
        for bias in (-1, 1):
            initial = sum(scores) + bias
            assert all(bias*(2**(i+1)*initial + k) > 0 for i, k in enumerate(scores))
    print("segment slack identities, tied displays", tests, displays)


def signs(s, d, z, y, extra):
    return (list(z) + [-z[(i-d) % s] for i in range(s)] +
            [v for a in y for v in (a, -a)] + [y[0]]*extra)


def rotations(s, extra):
    n = 4*s + extra
    assert n < 8*s
    pairs = list(product(range(s), repeat=2))
    edges = list(combinations(range(n), 2))
    triples = list(combinations(range(n), 3))
    count = 0
    for d in range(s):
        literals = signs(s, d, range(1, s+1), range(s+1, 2*s+1), extra)
        tight = [e for e in triples if any(literals[i] == -literals[j]
                                           for i, j in combinations(e, 2))]
        changes = [[] for _ in range(s)]
        for j, l in pairs:
            rectangle = []
            for a, b in product((-1, 1), repeat=2):
                z = [(-1)**(i+1) for i in range(s)]
                y = [(-1)**i for i in range(s)]
                z[j], y[l] = a, b
                rectangle.append((a*b, signs(s, d, z, y, extra)))
            assert all(not mono(x, e) for _, x in rectangle for e in tight)
            # Four actual words. The signed sum of mono on a triple is
            # the sum of its three entries in the expected template.
            for i, k in edges:
                r, t = literals[i], literals[k]
                target = 0
                if sorted((abs(r), abs(t))) == [j+1, s+l+1]:
                    target = 1 if r*t > 0 else -1
                assert sum(a*x[i]*x[k] for a, x in rectangle) == 4*target
            for c in range(s):
                col = []
                for i, b in pairs:
                    plus = (i, s+(i+c) % s, 2*s+2*b)
                    minus = (i, s+(i+c) % s, 2*s+2*b+1)
                    val = sum(a*(mono(x, plus)-mono(x, minus)) for a, x in rectangle)
                    expected = int(b == l)*(int(i == j)-int((i+c-d) % s == j))
                    assert val == 2*expected
                    col.append(expected)
                    count += 1
                changes[c].append(col)
        for c, cols in enumerate(changes):
            assert rank(cols) == s*(s-gcd(s, c-d))
    print("shifts s, spares, entries", s, extra, count)


def threshold():
    # Bound log 2 by lower and upper rectangles on [1,2]. Round
    # the allowed H up and the length up to test a worse integer case.
    lo = sum(Fraction(1, i) for i in range(101, 201))
    hi = sum(Fraction(1, i) for i in range(100, 200))
    assert Fraction(69, 100) < lo < hi < Fraction(7, 10)
    for k in range(20, 31):
        n = 2**k
        upper = ceil(n**3 / (2**48 * (lo*k)**3))
        r = 3
        while 4*comb(r, 3) <= upper:
            r += 1
        assert 4*comb(r-1, 3) <= upper < 4*comb(r, 3)
        length = ceil(2*r*(2+3*k)*hi)
        s = n//8  # even the excluded lower endpoint works for these estimates
        assert 16*length <= s
        assert 2*(s*s-s-4*s*length-1) >= s*s
    print("rounded cap and length passed for powers 20 through 30")


if __name__ == "__main__":
    for n in (8, 9):
        tables(n)
    segment_lift()
    for s in (2, 3, 4, 5):
        for h in (0, 4*s-1):
            rotations(s, h)
    threshold()
