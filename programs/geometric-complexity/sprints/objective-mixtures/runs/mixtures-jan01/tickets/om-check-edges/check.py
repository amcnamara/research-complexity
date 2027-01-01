"""Finite adverse checks for the three edge-frequency statements, all exact."""
from collections import Counter
from itertools import combinations, product
from math import comb

counts = Counter()
K = 18  # r = 6, c = 3
modes = tuple(product((0, 1), repeat=2))


def original(A, s, t, v):
    # Direct reading of the specified singles and pairs.
    return (t - s*t + sum((s-t)*v[i] for i in A)
            + sum(v[i]*v[j] for i, j in combinations(A, 2)))


def masks(d, f, rotation):
    # d extra high labels, f of them occasionally absent, all equally often.
    label = lambda i: (i+rotation) % K
    high = [label(i) for i in range(3+d)]
    law = Counter()
    for light in combinations(range(6, 12), 3-d):
        A = frozenset(high + [label(i) for i in light])
        law[A] += 32-f
        for i in range(f):
            law[(A-{high[3+i]}) | {label(12+i)}] += 1
    return law


def per_atom(A, e, high, omitted, s, t, v, guesses, roles):
    # Check only indices that occur on this atom. Dummy index K has bit zero.
    absent = [a for a in range(len(omitted)) if K+a not in e]
    light = sum(v[i] for i in e if i < K)
    true = [v[i]*(i in high) for i in range(K)] + [-v[omitted[a]] for a in absent]
    pred = [v[i]*guesses[i] for i in range(K)] + [-v[roles[a]] for a in absent]
    wrong = sum((i in high) != guesses[i] for i in range(K))
    wrong += sum(omitted[a] != roles[a] for a in absent)
    j, jhat = sum(true), sum(pred)
    assert j + light == sum(v[i] for i in A)
    shift = s+1-t + sum(pred[:K]) - sum(v[i] for i in roles)
    hit = light + sum(v[roles[i-K]] for i in e if i >= K)
    assert hit + shift == jhat + light + s + 1 - t
    if shift < 0:
        hit, shift = 3-hit, -shift
        counts["complements"] += 1
    if shift:
        cost = (shift-1)*(shift-2)//2 + (shift-1)*hit + comb(hit, 2)
    else:
        cost = int(hit in (0, 3))
        counts["monochromatic calls"] += 1

    # Sum all pair contributions by squares, independently of the edge formulas.
    norm = sum(a*a for a in true) - sum(a*a for a in pred)
    light_count = sum(i < K for i in e)
    reserve = K+8 - 2 - (len(true)-1) - light_count
    pieces = (2*wrong + (s-t)*(j-jhat) + (norm-j+jhat)//2,
              (len(true)-1)*wrong + (j*j-jhat*jhat-norm)//2,
              light_count*wrong + light*(j-jhat),
              reserve*wrong)
    assert reserve == 4+len(roles)-2*len(absent) >= 1
    assert min(pieces) >= 0
    paid = cost+sum(pieces)
    assert paid == original(A, s, t, v)+(K+8)*wrong
    counts["atom payments"] += 1
    return paid, wrong


def core_rows():
    # The same four edge vertices on every row, including the zero vertex.
    coordinates = ((K, K+1), (K+1, K+2), (6, 7))
    # Fixed product law on terminal choices for each d. Both slots can
    # predict the very same label even if its membership bit is guessed zero.
    choices = {}
    for d in range(4):
        choices[d] = [(bits + (0,)*(K-2), roles)
                      for bits in modes for roles in product((0, K), repeat=d)]
    for d in range(4):
        for f, rotation in product(range(d+1), (0, 5)):
            law = masks(d, f, rotation)
            total = sum(law.values())
            p = [sum(w for A, w in law.items() if i in A) for i in range(K)]
            high = {i for i in range(K) if 16*p[i] >= 15*total}
            certain = {i for i in range(K) if p[i] == total}
            assert len(high) == 3+d and len(certain) == 3+d-f
            assert max(p[i] for i in range(K) if i not in high)*2 <= total
            omitted = sorted(high-certain) + [K]*(d-f)
            transformed = {A: (A-high) | {K+a for a, i in enumerate(omitted)
                                         if i in A or i == K} for A in law}
            assert all(len(e) == 3 for e in transformed.values())
            values = [0]+[sum(w for A, w in law.items() if i in transformed[A]
                              and j in transformed[A]) for i, j in coordinates]
            deficits = [max(values)-b for b in values]
            if deficits.count(0) > 1 and max(deficits) > 0:
                counts["laws with ties and losers"] += 1
            if len(certain) > 3:
                counts["ambiguous laws"] += 1
            # Use every admissible core for the lower projection.
            for C in combinations(certain, 3):
                counts["core presentations"] += 1
                for n, (s, t) in product(range(4), modes):
                    bits = [int(i in C[:n] or (i not in C and i % 3 != 1))
                            for i in range(K)] + [0]
                    if n == 0 and (s, t) == (0, 1):
                        for A in law:
                            outside = A-set(C)
                            cut = sum(bits[i] != bits[j] for i, j in combinations(outside, 2))
                            assert 2*original(A, s, t, bits) == 2-cut
                    raw, paid, errors = 0, 0, 0
                    for A, w in law.items():
                        raw += w*original(A, s, t, bits)
                        for guesses, roles in choices[d]:
                            cost, wrong = per_atom(A, transformed[A], high, omitted, s, t,
                                                   bits, guesses, roles)
                            paid += w*cost
                            errors += w*wrong
                    # Clear the denominators for terminal and vertex interpolation.
                    for q in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0),
                              (0, 0, 0, 1), (3, 2, 5, 7)):
                        b = sum(q)
                        slack = sum(a*u for a, u in zip(q, deficits))
                        assert slack == b*max(values)-sum(a*u for a, u in zip(q, values))
                        size = len(choices[d])
                        assert b*paid+size*slack == size*(b*raw+slack)+b*(K+8)*errors
                        counts["joint checks"] += 1
    assert counts["laws with ties and losers"] and counts["complements"]
    # On the d=0 uniform law, pretending to have three always present
    # positions gives six points per atom. These readings are outside W.
    law = masks(0, 0, 0)
    bad = [(A-{0, 1, 2}) | {K, K+1, K+2} for A in law]
    assert {comb(len(A), 2) for A in bad} == {15}


def rectangles():
    # All distinct intersections of word supports of the rows, as bit sets.
    for m in range(3, 8):
        words = list(product((0, 1), repeat=m))
        supports = []
        closed = {(1 << len(words))-1}
        for i, j, k in combinations(range(m), 3):
            for a, b in modes:
                mask = sum(1 << n for n, x in enumerate(words)
                           if x[i] == x[j]^a == x[k]^b)
                supports.append(mask)
                closed |= {u & mask for u in closed}
        assert sum(u.bit_count() for u in supports) == len(words)*comb(m, 3)
        best = max(u.bit_count()*sum((u & row) == u for row in supports) for u in closed)
        assert 8*best <= 5*len(words)
        assert (8*best == 5*len(words)) == (m >= 5)
        print("blocks, intersections, maximum area", m, len(closed), best)


def tight(blocks):
    labels = set().union(*(a | b for a, b in blocks))
    return {frozenset((i, j, k)) for a, b in blocks for i, j in product(a, b)
            for k in labels-{i, j}}


def small_pairs():
    # Values +1 on opposite signs, -2 on equal signs. The triangle
    # form detects exactly the monochromatic triples. At m=3 the
    # survival probability really exceeds 1/m for a single comparison.
    def pairings(labels):
        if not labels:
            yield []
            return
        for i in range(1, len(labels)):
            for tail in pairings(labels[1:i]+labels[i+1:]):
                yield [({labels[0]}, {labels[i]})]+tail

    for m in (3, 4):
        families = [tight(P) for P in pairings(tuple(range(2*m)))]
        survive = []
        for subset in combinations(range(2*m), m):
            same = {frozenset(e) for e in combinations(range(2*m), 3)
                    if sum(i in subset for i in e) in (0, 3)}
            good = {i for i, T in enumerate(families) if not T & same}
            assert len(good)*comb(2*m, m) == 2**m*len(families)
            assert (len(good)*m > len(families)) == (m == 3)
            survive.append(good)
        if m == 3:
            assert all(len(U | V) < len(families) for U, V in combinations(survive, 2))
        print("blocks, surviving pairings, all pairings", m, len(survive[0]), len(families))


def subdivisions():
    # A single list including every edge test. Keep an anchor, isolate the
    # other labels, and check all signs on the entire moving copy.
    m, s, n = 12, 2, 54
    assert comb(n, 2) < m**(2*s-1)
    blocks = [({i, i+1}, {i+2, i+3}) for i in range(6, n, 4)]
    T = tight(blocks)
    edges = {frozenset(p) for A in T for p in combinations(A, 2)}
    edges |= {frozenset(p) for p in combinations(range(3), 2)}
    for i, j in combinations(range(n), 2):
        assert ({i, j} in edges) == (j < 3 or i >= 6)
    print("edge tests, tight triples, permanent zero signs", comb(n, 2), len(T),
          comb(n, 2)-len(edges))

    # Two equality branches. The first test costs two pairs, the next
    # depends on its zero sign and uses differences within earlier pairs.
    first = [({i}, {i+1}) for i in range(0, 28, 2)]
    second = [({i}, {i+2}) for i in range(4, 28, 4)]
    A, B = tight(first), tight(second)
    C = [frozenset(u) for u in combinations(range(12, 28, 4), 3)]
    assert len(C) == 4

    def scores(e):
        p = [int(i in e) for i in range(28)]
        d = [p[i]-p[i+1] for i in range(0, 28, 2)]
        return d[0]*d[1], (d[2]-d[3])*(d[4]-d[5]), p[0]*p[1]

    assert {scores(e)[0] for e in map(frozenset, combinations(range(28), 3))} == {-1, 0, 1}
    assert {scores(e)[1] for e in map(frozenset, combinations(range(4, 28, 2), 3))} == {-1, 0, 1}
    assert all(scores(e)[:2] == (0, 0) for e in A | B | set(C))
    # Minkowski sum of three independent segments. The final rows
    # have positive weight on both old tight families and one moving atom.
    for c in C:
        totals = [sum(sum(a*b for a, b in zip(u, scores(e))) for e in A | B | {c})
                  for u in product((0, 1), repeat=3)]
        assert {i for i, x in enumerate(totals) if x == max(totals)} == {1, 3, 5, 7}
        for bits in product((0, 1), repeat=4):
            v = [0]*28
            for j, i in enumerate(range(4, 28, 4)):
                v[i] = 0 if j < 2 else bits[j-2]
                v[i+2] = 1-v[i]
            for i in range(0, 28, 2):
                v[i+1] = 1-v[i]
            assert all(0 < sum(v[i] for i in e) < 3 for e in A | B)
            counts["nested words"] += 1
    print("nested tight families, final pure alternatives", len(A), len(B), len(C))


if __name__ == "__main__":
    core_rows()
    rectangles()
    small_pairs()
    subdivisions()
    for key in sorted(counts):
        print(key, counts[key])
