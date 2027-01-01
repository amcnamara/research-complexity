"""Exact finite controls for the addition bound. No output values are required."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def basis(rows, x):
    x = list(map(F, x))
    for pos, row in rows:
        x = [u - x[pos]*v for u, v in zip(x, row)]
    if not any(x):
        return False
    i = next(j for j, u in enumerate(x) if u)
    rows.append((i, [v/x[i] for v in x]))
    return True


def records():
    # Raw names 0..4, addition names 5..8. Each tuple is a maximum
    # of the named values. Each consecutive pair feeds a sum.
    menus = [(0, 1, 2), (2, 3), (1, 3, 5), (2, 4, 5),
             (0, 2, 4, 6), (0, 1, 3, 5), (1, 2, 4, 7), (0, 5, 6, 7)]
    seen, coarse, distinct = {}, {}, set()
    extra, overlaps, samples = 0, 0, 0
    for price in product(range(-3, 4), repeat=4):
        vals = [0, *price]
        winners = []
        for j, menu in enumerate(menus):
            mx = max(vals[k] for k in menu)
            winners.append(tuple(k for k in menu if vals[k] == mx))
            if j % 2:
                vals.append(mx+vals[winners[j-1][0]])
        record = tuple(winners)
        distinct.add(record)
        for reverse in (False, True):
            forms = [tuple(int(i == k) for k in range(1, 5)) for i in range(5)]
            edges, chosen, extra_rows = [], [], []
            for j, win in enumerate(winners):
                a = win[-1 if reverse else 0]
                chosen.append(a)
                edges.append((j, a))
                if j % 2:
                    forms.append(tuple(u+v for u, v in zip(forms[a], forms[chosen[-2]])))
            assert all(sum(x*y for x, y in zip(p, price)) == v for p, v in zip(forms, vals))
            only = tuple(chosen.count(k) for k in range(9))
            coarse.setdefault(only, set()).add(record)
            for j, win in enumerate(winners):
                for k in win:
                    gap = [u-v for u, v in zip(forms[chosen[j]], forms[k])]
                    if basis(extra_rows, gap):
                        edges.append((j, k))
            assert len(extra_rows) <= 4
            extra = max(extra, len(extra_rows))
            code = (tuple(sum(i == j for i, _ in edges)-1 for j in range(8)),
                    tuple(sum(k == l for _, k in edges) for l in range(9)))
            if code in seen:
                assert seen[code] == record
                overlaps += 1
            else:
                seen[code] = record
            samples += 1
    ambiguous = sum(len(v) > 1 for v in coarse.values())
    assert ambiguous and overlaps and extra == 4
    print("degree tests, records, codes, repeated codes, ambiguous coarse codes, rank",
          samples, len(distinct), len(seen), overlaps, ambiguous, extra)


def selector_test():
    # Two groups of two, one subblock, two counter bits per group.
    count = tight = bad = 0
    for first, second in product(permutations((1, 2)), repeat=2):
        orders = [first, second]
        for bits in product((0, 1), repeat=12):
            X = [bits[0:2], bits[2:4]]
            a, b = bits[4:6], bits[6:8]
            u = [bits[8]+2*bits[9], bits[10]+2*bits[11]]
            s = list(map(sum, X))
            P = (sum(a)-1)**2+(sum(b)-1)**2
            P += sum(a[i]*b[j] for i in range(2) for j in range(i+1))
            P += sum((s[i]-a[i]-u[i])**2+(1-b[i])*u[i] for i in range(2))
            corr = sum(a[i]*s[i] for i in range(2))
            gap = 9*P+corr-s[0]**2-s[1]**2
            gap += sum((2*orders[p][q]-1)*X[0][p]*X[1][q] for p in range(2) for q in range(2))
            valid = a == (1, 0) and b == (0, 1) and s[0] == 1 and u == [0, s[1]]
            pref = valid and all((r <= s[1]) == bool(z) for r, z in zip(orders[X[0][1]], X[1]))
            assert (P == 0) == valid and gap >= 0 and (gap == 0) == pref
            count += 1
            tight += gap == 0
            bad += gap-corr < 0
    assert tight == 24 and bad == tight
    print("small price and word combinations, tight, negatives without correction", count, tight, bad)


def weights(b, ell):
    base = 1+4*b*b*ell**4
    exponents = [2*b*i*i+i for i in range(b)]
    assert len({p+q for i, p in enumerate(exponents) for q in exponents[i:]}) == b*(b+1)//2
    return [base**p for p in exponents]


def mixed():
    # A group serves in both roles. Check the entire mixed quadratic at legal modes.
    r, b, ell = 3, 2, 3
    A = weights(b, ell)
    s = b*ell
    orders = list(permutations(range(1, ell+1)))
    pi = {(i, j, p, q): orders[(17*i+3*j+p+q) % len(orders)]
          for i, j in combinations(range(r), 2) for p in range(s) for q in range(b)}
    tested = hits = 0
    for i, j in combinations(range(r), 2):
        for p, z in product(range(s), product((0, 1), repeat=s)):
            X = [[0]*s for _ in range(r)]
            X[i][p] = 1
            X[j] = list(z)
            gap = 0
            for q, weight in enumerate(A):
                block = range(q*ell, (q+1)*ell)
                for l in range(r):
                    w = sum(X[l][h] for h in block)
                    gap += weight*((l == i)*w-w*w)
                for l, m in combinations(range(r), 2):
                    for a in range(s):
                        gap += weight*X[l][a]*sum((2*pi[l,m,a,q][h % ell]-1)*X[m][h] for h in block)
            pref = True
            for q in range(b):
                word = z[q*ell:(q+1)*ell]
                pref &= all((pos <= sum(word)) == bool(x) for pos, x in zip(pi[i,j,p,q], word))
            assert gap >= 0 and (gap == 0) == pref
            tested += 1
            hits += pref
    print("mixed legal modes, tight", tested, hits)


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def rays():
    ell = 3
    opts = list(permutations(range(1, ell+1)))
    pairs = []
    for p, q, r in permutations(opts, 3):
        readings = []
        for j in range(1, ell):
            ind = [i for i, t in enumerate(p) if t <= j]
            readings.append(tuple(sum(2*t[i]-1 for i in ind)-j*j for t in [q, r]))
        assert det(*readings)
        pairs.append(readings)
    A = weights(2, ell)
    tests = 0
    for x, y in product(pairs, repeat=2):
        gaps = [tuple(A[0]*a+A[1]*b for a, b in zip(u, v)) for u, v in product(x, y)]
        for p, q in combinations(gaps, 2):
            assert det(p, q)
            tests += 1
    # Equal weights allow the two mixed choices to give the same row.
    u, v = pairs[0]
    assert not det(tuple(a+b for a, b in zip(u, v)), tuple(a+b for a, b in zip(v, u)))
    print("two-block triples, nonparallel pair tests", len(pairs)**2, tests)


if __name__ == "__main__":
    records()
    selector_test()
    mixed()
    rays()
