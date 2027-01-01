"""Exact fixtures for flags.md. No construction of the general fan is presumed."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def loss(mask, word):
    s, t, labels = word
    j = len(mask & labels)
    return (j + s - t) * (j + s - t - 1) // 2


def triangle(r):
    a = set(range(r))
    b = list(range(r, 3*r))
    pairs = [set(p) for p in combinations(b, 2)]
    rows = [(a, (0, 1, set()))]
    for i, j in enumerate(b):
        for h in a:
            rows.append((a - {h} | {j}, (0, 1, {h} | set(b[:i]))))
    for p in combinations(a, 2):
        rows.append((a - set(p) | pairs[0], (0, 1, set(p))))
    for p in pairs[1:]:
        rows.append((a - {0, 1} | p, (0, 0, p)))
    d = comb(3*r, 2)
    assert len(rows) == d
    for i, (mask, word) in enumerate(rows):
        assert len(mask) == r and loss(mask, word) == 1
        assert all(loss(prev, word) == 0 for prev, _ in rows[:i])
    return comb(d+1, 2)


def digits():
    # At an endpoint of a clipped transition the band is open.
    count = failures = 0
    d = 3
    k, n = 4*d*d, 8
    rho = F(1, 2*k)
    for point in range(2*4*k*n+1):
        value = F(point, 4*k*n) - 1
        bad = 0
        for j in range(k):
            val = n*(value+1) + F(j, k)
            u = val
            out = 0
            for place in (16, 8, 4, 2, 1):
                bit = min(1, max(0, 1+(u-place)/rho))
                if bit not in (0, 1):
                    assert val % 1 > 1-rho
                    bad += 1
                    break
                u -= place*bit
                out += place*bit
            else:
                assert out == int(val) and abs(F(out, n)-1-value) <= F(1, n)
            count += 1
        assert bad <= 1
        failures += bad
    return count, failures


def family(r):
    h = 2*r
    cube = [set(m) for m in product(*[(2*i, 2*i+1) for i in range(r)])]
    apex = [{h} | {2*i+2+b for i, b in enumerate(x)}
            for x in product((0, 1), repeat=r-1)]
    return cube, apex


def deletion(r):
    cube, _ = family(r)
    for mask in cube:
        for j in range(3*r):
            assert any((j in other) == (j in mask) and len(mask-other) >= 2
                       for other in cube)
    return 3*r*len(cube)


def mixture_edges():
    # r=3. All 4 modes on all subsets of the 7 used labels.
    r = 3
    cube, apex = family(r)
    n = len(cube)
    base = [a for a in cube if 0 in a]
    cut = F(1, n+1)
    values = [F(0), F(1, 2**160), cut, cut+F(1, 2**90), F(1, 2), F(1)]
    cols = [(p, high) for p in range(len(apex)) for high in (0, 1)]
    words = [(s, t, {i for i in range(2*r+1) if m >> i & 1})
             for s, t in product((0, 1), repeat=2) for m in range(2**(2*r+1))]
    coefficients = {}
    losses = {}
    for word_id, x in enumerate(words):
        mean = F(sum(loss(a, x) for a in cube), n)
        losses[word_id] = mean
        for p, high in cols:
            one = loss(apex[p], x)
            # Three used colors: 0, dim(F), dim(F)+1. The low simplex
            # uses the first transversal, the high simplex a joined facet.
            coefficients[p, high, word_id] = (
                one if high else loss(cube[0], x),
                F(sum(loss(a, x) for a in base)+one, len(base)+1) if high else mean,
                (n*mean+one)/(n+1))
    total = contacts = zero = wrong = 0
    c = 100
    length = c*2*len(cols)*len(words)
    for y, tip in enumerate(apex):
        for u in values:
            alpha = (max(0, ((n+1)*u-1)/n),
                     max(0, 1-(n+1)*u),
                     min((n+1)*u, (1-u)*(n+1)/n))
            assert sum(alpha) == 1 and min(alpha) >= 0
            true = [(1-u)*losses[i]+u*loss(tip, x) for i, x in enumerate(words)]
            assert (1-u)*sum(loss(a, (0, 1, {0, 1})) for a in cube)/n + \
                u*loss(tip, (0, 1, {0, 1})) == u
            support = u*(r-1)+max(0, u-cut)
            for p, high in cols:
                # Independent verification against physical pair readings.
                def reading(a):
                    return int(2*r in a)*(len(a & apex[p])-1+high) - high*cut
                score = (1-u)*sum(map(reading, cube))/n+u*reading(tip)
                t = support-score
                mismatch = u*len(tip - apex[p])
                assert t == mismatch+max(0, (1-2*high)*(u-cut)) >= 0
                for i, m in enumerate(true):
                    coeff = coefficients[p, high, i]
                    assert min(coeff) >= 0
                    h = sum(a*b for a, b in zip(alpha, coeff))
                    if not t:
                        assert m == h
                    e = m-h+c*t
                    assert 0 <= e <= 2*c*t
                    atom = length*e/(2*c)
                    target = m+length*t
                    assert 0 <= atom <= length*t
                    assert h+(length-c)*t+F(2*c, length)*atom == target
                    total += 1
                    contacts += not t
                    zero += not target
                    wrong += m != h
    assert wrong > 0 and zero > 0
    return total, contacts, zero, wrong


if __name__ == "__main__":
    print("Triangle entries, r=3..12", sum(triangle(r) for r in range(3, 13)))
    print("Clipped digits, trials and failures", digits())
    print("Deletion witnesses, r=3..7", sum(deletion(r) for r in range(3, 8)))
    print("Entries, contacts, zeros, losing mismatches", mixture_edges())
