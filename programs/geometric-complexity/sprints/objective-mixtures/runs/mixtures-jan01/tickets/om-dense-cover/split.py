"""Checks for the fixed split and vertex tests. All quantities are integral."""

from collections import Counter
from itertools import combinations, product
from math import comb


def edge(i, j):
    return (i, j) if i < j else (j, i)


def price(t, sides, z, x):
    # Scale the z and X coordinates by eight.
    return sum(z[i]+z[j] if sides[i] == sides[j]
               else x[edge(i, j)]-z[i]-z[j] for i, j in combinations(t, 2))


def labels():
    # A matched bit has a specified positive side. An unopposed bit may
    # be taken positive by flipping its free variable. All its copies remain.
    choices = [((1, h), (-1, 1-h)) for h in (0, 1)]
    for n in range(1, 4):
        choices += [tuple((1, int(i < l)) for i in range(n)) for l in range(n+1)]
    # An opposite constant pair and a spare physically present unpaired label.
    extra = (((1, 0), (-1, 1)), ((1, 0),))
    for values in product(choices, repeat=3):
        bits, signs, sides = zip(*((b, s, a) for b, cs in enumerate(values+extra)
                                   for s, a in cs))
        ids = range(len(bits))
        mate = {i: j for i in ids for j in ids
                if bits[i] == bits[j] and signs[i] == -signs[j]}
        by_pattern = {}
        for t in product(*([i for i in ids if bits[i] == b] for b in range(3))):
            a, b, d = map(signs.__getitem__, t)
            by_pattern.setdefault((a*b, a*d), []).append(t)
        yield bits, sides, mate, by_pattern


def readings(law, sides):
    homogeneous, minority, cross = Counter(), Counter(), Counter()
    for t, v in law.items():
        if len({sides[i] for i in t}) == 1:
            for i in t:
                homogeneous[i] += v
        else:
            for i in t:
                if sum(sides[j] == sides[i] for j in t) == 1:
                    minority[i] += v
            for i, j in combinations(t, 2):
                if sides[i] != sides[j]:
                    cross[edge(i, j)] += v
    return [homogeneous[i]-minority[i] for i in range(len(sides))], cross


def check_split():
    count = pats = laws = saturations = combined = 0
    for bits, sides, mate, pat in labels():
        count += 1
        ids = range(len(bits))
        tight = [t for t in combinations(ids, 3) if any(mate.get(i) in t for i in t)]
        for ts in pat.values():
            pats += 1
            for weights in ([1]*len(ts), range(1, len(ts)+1),
                            [10**30]+[1]*(len(ts)-1), [2**i for i in range(len(ts))]):
                laws += 1
                law = dict(zip(ts, weights))
                sigma, cross = readings(law, sides)
                assert all(sigma[i]*sigma[j] >= 0 for i, j in mate.items())
                M = max(map(abs, sigma))
                free = [(w, i, j) for (i, j), w in cross.items()
                        if i not in mate and j not in mate]
                z, x = [0]*len(bits), Counter()
                if free and max(free)[0] > M:
                    M, i, j = max(free)
                    x[edge(i, j)] = 8
                else:
                    i = max(ids, key=lambda j: abs(sigma[j]))
                    z[i] = 1 if sigma[i] > 0 else -1
                    if i in mate:
                        z[mate[i]] = z[i]
                assert M > 0
                for (i, j), w in cross.items():
                    d = 3-bits[i]-bits[j]
                    assert w <= (2+bits.count(d))*M
                for i, j in mate.items():
                    x[edge(i, j)] = 8+2*z[i]
                assert all(sum(abs(z[i]) for i in ids if sides[i] == h) <= 1
                           for h in (0, 1))
                assert all(sum(x[edge(i, j)] for j in ids if j != i) <= 8+2*z[i]
                           for i in ids)
                val = sum(weight*price(t, sides, z, x) for t, weight in law.items())
                assert val >= 2*M
                assert val == 2*sum(a*b for a, b in zip(z, sigma)) + sum(
                    w*x[e] for e, w in cross.items())
                assert all(price(t, sides, z, x) == 8 for t in tight)
                saturations += len(tight)
                # In units of 1/(8D), put a small nonzero value on each
                # signed coordinate and on every available cross edge.
                D = 4*len(bits)
                qz = [(-1)**i * (1+i%3) for i in ids]
                qx = Counter({(i, j): 2 + (i+j)%5 for i, j in combinations(ids, 2)
                              if sides[i] != sides[j]})
                assert all(sum(abs(qz[i]) for i in ids if sides[i] == h) < D
                           for h in (0, 1))
                assert all(sum(qx[edge(i, j)] for j in ids if j != i) < 8*D+2*qz[i]
                           for i in ids)
                mixed_score = sum(w*price(t, sides, qz, qx) for t, w in law.items())
                bound = 2*sum(abs(qz[i]) for i in ids if bits[i] < 3)
                bound += sum((2+bits.count(3-bits[i]-bits[j]))*v
                             for (i, j), v in qx.items() if bits[i] < bits[j] < 3)
                assert mixed_score <= M*bound
                assert all(price(t, sides, qz, qx) < 8*D for t in tight)
                combined += len(cross)
    return count, pats, laws, saturations, combined


def certificate(law, sides):
    sigma, cross = readings(law, sides)
    pairs = [(i, i+1) for i in range(0, len(sides), 2)]
    d = [cross[i, j]+sigma[i]+sigma[j] for i, j in pairs]
    assert d[0] < 0 and all(abs(u) < -d[0] for u in d[1:])
    alpha2 = [d[i//2]-2*s for i, s in enumerate(sigma)]
    assert min(alpha2) > 0
    for i, _ in pairs:
        for _, j in pairs:
            w = cross[edge(i, j)]
            if i+1 == j:
                assert alpha2[i]+alpha2[j] == 2*w
            else:
                assert alpha2[i]+alpha2[j] > 2*w
    z = [-1, -1]+[0]*(len(sides)-2)
    x = Counter({(i, j): 8+2*z[i] for i, j in pairs})
    val = sum(weight*price(t, sides, z, x) for t, weight in law.items())
    assert val == 4*sum(alpha2)-2*d[0]


def totals(law):
    singles, edges = Counter(), Counter()
    for t, wt in law.items():
        for i in t:
            singles[i] += wt
        for e in combinations(t, 2):
            edges[e] += wt
    return singles, edges


def repeated():
    count = 0
    for m in range(3, 8):
        n = 4*m
        sides = [0, 1]*(2*m)
        base = Counter({t: 10**12 for t in combinations(range(n), 3)
                        if any((i ^ 1) in t for i in t)})
        base[0, 3, 5] += 10**6
        base_s, base_e = totals(base)
        certificate(base, sides)
        for i, j, k in combinations(range(m), 3):
            for t, u in product(range(2), repeat=2):
                a, b, d = 4*i, 4*j+t, 4*k+u
                law = base.copy()
                for tri, step in [((a, b, d), 1), ((b, b^1, a^1), 1),
                                  ((a, a^1, b), -1), ((b, b^1, d), -1)]:
                    law[tuple(sorted(tri))] += step
                assert min(law.values()) > 0
                s, e = totals(law)
                assert s == base_s
                assert len((e-base_e)+(base_e-e)) == 4
                certificate(law, sides)
                count += 1
    return count


def triangles():
    # Each bit pair is fixed (0), permits one product (+1 or -1), or
    # neither (2). Count all products that meet these restrictions.
    patterns = [(x, y, x*y) for x, y in product((-1, 1), repeat=2)]
    states = (0, 1, -1, 2)
    table = {t: sum(all(a == 0 or a == b for a, b in zip(t, sig))
                    for sig in patterns) for t in product(states, repeat=3)}
    assert all(x > 0 for t, x in table.items() if 0 in t and 2 not in t)
    count = 0
    for m in (3, 4, 5):
        idx = {e: j for j, e in enumerate(combinations(range(m), 2))}
        triples = [tuple(idx[e] for e in combinations(t, 2))
                   for t in combinations(range(m), 3)]
        for arr in product(states, repeat=len(idx)):
            count += 1
            f, b = arr.count(0), arr.count(2)
            B = sum(table[arr[i], arr[j], arr[k]] for i, j, k in triples)
            assert (m-1)*(f-b) <= 6*B+2*f
            K = 2*(len(idx)-f+b)
            assert (m-1)*K >= 2*((m-1)*(comb(m, 2)-m)-6*B)
    return count


if __name__ == "__main__":
    print("placements, profiles, laws, saturations, cross bounds:", *check_split())
    print("repeated-label patterns:", repeated())
    print("edge-type arrays:", triangles())
