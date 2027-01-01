"""Small exact tests of the paired-label argument, independent of any lift."""
from fractions import Fraction
from itertools import combinations, product


def g(x):
    return (x-1)*(x-2)//2


def samples():
    # The third check has two separate occurrences of each bit.
    groups = ((0, 1, 2), (3, 4, 5), (0, 0, 1, 1, 2, 2))
    totals = (1, 2, 2)
    words = [tuple(int(i == a or (i >= 3 and i != b)) for i in range(6))
             for a in range(3) for b in range(3, 6)]
    assert { (x[0], x[3]) for x in words } == set(product(range(2), repeat=2))
    assert all([sum(x[i] for i in t) for t in groups] == list(totals) for x in words)
    return groups, totals, words


def data(groups, totals, bits, signs):
    vals = {}
    masks = set()
    p = 'pin'
    vals[p] = 1
    pos = [(i, 1) for i in range(6)]
    neg = [(i, -1) for i in range(6)]
    for i in range(6):
        vals[pos[i]] = bits[i] if signs[i] > 0 else 1-bits[i]
        vals[neg[i]] = 1-vals[pos[i]]
    ones = []
    for row, (items, total) in enumerate(zip(groups, totals, strict=True)):
        ordinal = 0
        for j, i in enumerate(items):
            ordinal += bits[i]
            ls = [(row, j, h) for h in range(1, total+1)]
            for a in ls:
                vals[a] = int(bits[i] and ordinal == a[-1])
            ones.append(frozenset([(i, -signs[i]), *ls]))
        for h in range(1, total+1):
            ones.append(frozenset((row, j, h) for j in range(len(items))))
    masks.add(frozenset([p]))
    for a in vals:
        masks.add(frozenset([p, a]))
    for i in range(6):
        pair = frozenset([pos[i], neg[i]])
        masks.add(pair)
        for a in vals:
            masks.add(pair | {a})
    for t in ones:
        assert sum(vals[a] for a in t) == 1
        masks.add(t)
        for a in [p] + pos + neg:
            if a not in t:
                masks.add(t | {a})
    assert all(g(sum(vals[a] for a in t)) == 0 for t in masks)
    for D in ((), (0,), (3,), (0, 3)):
        assert g(sum(vals[(i, signs[i])] for i in D)) == g(sum(bits[i] for i in D))
    return vals, masks


def moments():
    groups, totals, words = samples()
    coeffs = [(1,)*9, (1, -1, *([0]*7)), tuple(range(-4, 5)),
              (1, -1, 0, -1, 1, 0, 0, 0, 0)]
    tight = count = pure = 0
    for signs in product((1, -1), repeat=6):
        rows = []
        prior = None
        for x in words:
            v, masks = data(groups, totals, x, signs)
            assert prior is None or masks == prior
            prior = masks
            tight += len(masks)
            rows.append([v[(i, 1)]-v[(i, -1)] for i in range(6)])
        for coeff in coeffs:
            y = [sum(w*x[i] for x, w in zip(rows, coeff, strict=True)) for i in range(6)]
            Y = [[sum(w*x[i]*x[j] for x, w in zip(rows, coeff, strict=True))
                  for j in range(6)] for i in range(6)]
            assert all(Y[i][i] == sum(coeff) for i in range(6))
            pure += int(not any(y) and any(map(any, Y)))
            for t, total in zip(groups, totals, strict=True):
                for j in range(6):
                    assert sum(signs[i]*Y[i][j] for i in t) == (2*total-len(t))*y[j]
                    count += 1
    assert pure > 0
    print('tight entries, signed column equations, pure pair cases', tight, count, pure)


def guard():
    # Check the same list of tests across every signed layout. The
    # singleton readings should contain all corners for either free bit.
    groups, totals, words = samples()
    union = set()
    for signs in product((1, -1), repeat=6):
        _, masks = data(groups, totals, words[0], signs)
        union.update(masks)
    entries = corners = 0
    for signs in product((1, -1), repeat=6):
        hits = set()
        for bits in words:
            vals, _ = data(groups, totals, bits, signs)
            # Terms from other signs need only be nonnegative.
            for t in union:
                assert g(sum(vals[i] for i in t)) >= 0
                entries += 1
            hits.add(tuple(1-g(vals[(j, signs[j])]) for j in (0, 3)))
        assert hits == set(product(range(2), repeat=2))
        corners += len(hits)
    print('guard masks, entries, corners over signs', len(union), entries, corners)


def padding():
    # Independently average the original contributions, then take finite
    # differences. The answer should contain no term on the fillers.
    tested = 0
    for r in (3, 4, 6):
        L = range(r)
        F = range(r, r+4)
        for pair in combinations([*L, *F], 2):
            def read(T):
                fillers = list(combinations(L, r-len(T)))
                return Fraction(sum(-int(set(pair) <= set(J) | set(T)) for J in fillers),
                                len(fillers))
            def mixed(i, j):
                return read([i, j])-read([i])-read([j])+read([])
            def sign(i):
                return 1 if i % 2 == r % 2 else -1
            observed = sum(sign(i)*sign(j)*mixed(i, j) for i in F[:2] for j in F[2:])
            assert observed == -sum(sign(i)*sign(j)*int(pair == (i, j))
                                    for i in F[:2] for j in F[2:])
            tested += 1
    print('padded pair tests', tested)


def signed_patterns():
    # The two formal coefficients are a and b. The forms here are a,
    # b and a+b, with desired values for the three observed signs.
    tested = 0
    for u, v in product(range(-2, 3), repeat=2):
        if u*v*(u+v) == 0:
            continue
        for L in product(range(-2, 3), repeat=3):
            choices = [s for s in product((1, -1), repeat=3)
                       if tuple(x*z for x, z in zip(s, (u, v, u+v), strict=True)) == L]
            assert len(choices) <= 1
            tested += 1
    print('fixed nonzero sign tests', tested)


if __name__ == '__main__':
    moments()
    guard()
    padding()
    signed_patterns()
