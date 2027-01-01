"""Physical-law checks for the two prescribed-graph controls."""

from collections import Counter
from itertools import combinations, product

from split import edge, readings


def value(t, q):
    return sum(q[e] for e in combinations(t, 2))


def cases():
    # Each paired sign may have one or two copies. On unopposed bits
    # try both sides together or either side alone.
    types = [((1, 0),), ((1, 1),), ((1, 0), (1, 1))]
    types += [((1, h),)*k + ((-1, 1-h),)*l
              for h, k, l in product(range(2), (1, 2), (1, 2))]
    for blocks in product(types, repeat=3):
        extra = (((1, 0), (1, 0), (-1, 1)), ((1, 0),))
        bit, sign, side = zip(*((a, s, h) for a, group in enumerate(blocks+extra)
                                 for s, h in group))
        yield bit, sign, side


def mixed():
    laws = profiles = partials = cancelled = count = 0
    for bit, sign, side in cases():
        count += 1
        ids = range(len(side))
        edges = list(combinations(ids, 2))
        triples = list(combinations(ids, 3))
        P = {(i, j) for i, j in edges if bit[i] == bit[j] and sign[i] != sign[j]}
        paired = {bit[i] for i, _ in P}
        # Leave diagonal copies out of the exception list, also include
        # some cross edges between unrelated classes.
        occurrence = [sum((bit[j], sign[j]) == (bit[i], sign[i]) for j in range(i))
                      for i in ids]
        G = {(i, j) for i, j in edges if side[i] != side[j] and
             (occurrence[i] != occurrence[j] or bit[i] != bit[j] and (i+j) % 5 == 0)}
        assert all(sum(i in e for e in P-G) <= 1 for i in ids)
        assert P-G and G & P
        tight = {t for t in triples if P.intersection(combinations(t, 2))}
        # Units 1/8. Each preimage below is tested on physical triangles.
        by_pattern = {}
        for t in product(*([i for i in ids if bit[i] == a] for a in range(3))):
            i, j, k = t
            by_pattern.setdefault((sign[i]*sign[j], sign[i]*sign[k]), []).append(t)
        for reps in by_pattern.values():
            profiles += 1
            lists = [[1]*len(reps), range(1, len(reps)+1), [10**45]+[1]*(len(reps)-1)]
            # On an atom of each type, use a different physical copy of
            # the paired bit. Its two coefficients can cancel exactly.
            active = paired.intersection(range(3))
            if len(active) == 1:
                a, = active
                homogeneous = [t for t in reps if len({side[i] for i in t}) == 1]
                minority = [t for t in reps if all(side[t[a]] != side[j] for j in t
                                                   if bit[j] != a)]
                if homogeneous and minority and homogeneous[0][a] != minority[-1][a]:
                    lists.append([int(t in (homogeneous[0], minority[-1])) for t in reps])
            for weights in lists:
                laws += 1
                law = {t: v for t, v in zip(reps, weights) if v}
                sigma, w = readings(law, side)
                groups = [tuple(i for i in ids if bit[i] == a) for a in paired]
                groups += [(j,) for j in ids if bit[j] not in paired]
                agg = [(sum(sigma[i] for i in b), b) for b in groups]
                if any(abs(net) < sum(abs(sigma[i]) for i in b) for net, b in agg):
                    cancelled += 1
                coeff, best = max(agg, key=lambda x: abs(x[0]))
                M = abs(coeff)
                free = max(((v, e) for e, v in w.items()
                            if all(bit[i] not in paired for i in e)), default=(0, None))
                z, x = [0]*len(side), Counter()
                extra = None
                if free[0] > M:
                    M, extra = free
                    if extra not in G:
                        x[extra] = 8
                else:
                    for i in best:
                        z[i] = 1 if coeff > 0 else -1
                assert 0 < M and sum(map(abs, z)) <= 4
                for i, j in P-G:
                    x[i, j] = 8+2*z[i]
                assert all(sum(v for e, v in x.items() if i in e) <= 8+2*z[i] for i in ids)
                q = {}
                for i, j in edges:
                    e = i, j
                    if e in P or e == extra:
                        q[e] = 8
                    elif bit[i] == bit[j] and bit[i] in paired:
                        q[e] = -8
                    elif side[i] == side[j]:
                        q[e] = z[i]+z[j]
                    else:
                        q[e] = -z[i]-z[j]
                    assert -8 <= q[e] <= 8
                    if e not in G:
                        limit = z[i]+z[j] if side[i] == side[j] else x[e]-z[i]-z[j]
                        assert q[e] <= limit
                for t in triples:
                    val = value(t, q)
                    assert val <= 8 and (t not in tight or val == 8)
                partials += len(triples)
                assert sum(v*value(t, q) for t, v in law.items()) >= 2*M
                for i, coef in enumerate(sigma):
                    assert abs(coef) <= M*(1+sum(bit.count(b) for b in range(3)
                                                 if b != bit[i]))
                for (i, j), v in w.items():
                    assert v <= (3+bit.count(3-bit[i]-bit[j]))*M
    assert cancelled > 0
    return count, profiles, laws, cancelled, partials


def star(n):
    # A single large sign class and one opposite copy, two more
    # repeated bits, a constant pair and one extra possible edge.
    labels = [(0, 1)]*n+[(0, -1)]
    labels += [(b, s) for b in (1, 2) for s in (1, 1, -1, -1)]
    labels += [(3, 1), (3, -1)]
    bit, sign = zip(*labels)
    N = len(labels)
    ids = range(N)
    edges = list(combinations(ids, 2))
    P = {(i, j) for i, j in edges if bit[i] == bit[j] and sign[i] != sign[j]}
    G = P | {edge(0, n+1)}
    tight = 0
    for t in combinations(ids, 3):
        if P.intersection(combinations(t, 2)):
            tight += 1
    assert 2*tight >= len(P)*(N-2)
    # Units 1/3. The moving contribution uses just the two small bits.
    for u, v in product((1, -1), repeat=2):
        q = {e: -3*sign[i]*sign[j] if bit[i] == bit[j]
             else u*v*sign[i]*sign[j] if (bit[i], bit[j]) == (1, 2) else 0
             for e in edges for i, j in [e]}
        assert all(-3 <= q[e] <= (3 if e in G else 1) for e in edges)
        assert sum(max(0, x) for x in q.values()) <= 3*(len(G)+N)
        for t in combinations(ids, 3):
            val = value(t, q)
            assert val <= 3
            if P.intersection(combinations(t, 2)):
                assert val == 3
            i, j, k = t
            if (bit[i], bit[j], bit[k]) == (0, 1, 2):
                if (sign[i]*sign[j], sign[i]*sign[k]) == (u, v):
                    assert val == 1
    return N, len(P), tight


if __name__ == "__main__":
    print("labelings, profiles, laws, cancellations, triangle checks:", *mixed())
    print("star (labels, opposite pairs, tight triples):", star(80))
