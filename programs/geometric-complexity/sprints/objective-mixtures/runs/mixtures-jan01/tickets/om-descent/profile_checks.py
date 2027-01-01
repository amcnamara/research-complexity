"""Rational fixtures for profiles.md on the direct two-of-six mixtures."""
from fractions import Fraction as F
from itertools import combinations, product

I = range(6)
PAIRS = tuple(combinations(I, 2))
M = 3
RHO = F(1, 16*M)
XI = F(1, 100)  # Checked on the fixtures only
K = len(I) / (RHO*XI)
FRACTIONS = (F(1, 12), F(11, 12), F(2, 12), F(10, 12))
MASKS = [tuple(int(i in a) for i in I) for a in PAIRS]
W = [(12, 0, 11, 0, 0, 0)] + [tuple(s**i for i in I) for s in range(2, 8)]


def distances(row):
    return [[sum(p*abs(a[i]-a[j]) for a, p in row) for j in I] for i in I]


def projection(d, weights):
    return tuple(sum(weights[j]*d[i][j] for j in I) for i in I)


def split(x):
    """Check (3) inside the fixed list, returning one column per leaf."""
    lo, hi = min(x), max(x)
    if lo == hi:
        return [(lo, [F(0)] * len(I))], []
    for n, gamma in enumerate(FRACTIONS, 1):
        v = lo + gamma*(hi-lo)
        if all(abs(a-v) >= RHO*(hi-lo) for a in x):
            break
    else:
        raise AssertionError("no threshold")
    left = [min(a, lo + max(0, v-a)/RHO) for a in x]
    right = [max(a, hi - max(0, a-v)/RHO) for a in x]
    assert left == [a if a < v else lo for a in x]
    assert right == [a if a > v else hi for a in x]
    first, f = split(left)
    second, g = split(right)
    assert n <= 2*min(len(first), len(second))+1
    cols = [(r, [p[i]+max(0, x[i]-v) for i in I]) for r, p in first]
    cols += [(r, [p[i]+max(0, v-x[i]) for i in I]) for r, p in second]
    return cols, [n]+f+g


def margins(row):
    d = distances(row)
    choices = (projection(d, w) for w in W)
    x = next(y for y in choices if all(abs(y[i]-y[j]) >= XI*d[i][j] for i, j in PAIRS))
    cols, tries = split(x)
    assert [v for v, _ in cols] == sorted(set(x))
    reps = [x.index(v) for v, _ in cols]
    for e, (_, col) in enumerate(cols):
        j = reps[e]
        assert all(K*col[i] >= len(I)*d[i][j] for i in I)
        assert all((col[i] == 0) == (d[i][j] == 0) for i in I)
    # Exhaust all leaf assignments, including collisions and wrong leaves.
    count = 0
    for leaf in product(range(len(cols)), repeat=len(I)):
        charged = sum(d[i][reps[leaf[i]]] for i in I)
        expected = sum(p * sum(abs(a[i]-a[reps[leaf[i]]]) for i in I)
                       for a, p in row)
        assert expected == charged
        count += 1
    return count, x, cols, tries


def triangular(x, cols):
    """The single fixed test with fractions 11/12 at root, 1/12 on left.

    Use pairs (direct value, coefficients on earlier entries) to check
    the displayed mass equations for this test and the actual deficit.
    """
    terms = []
    root = [(a, {}) for a in x]

    def split_terms(inputs, gamma):
        u = len(terms)
        lo = u+1  # This term records the negative minimum.
        terms.extend([inputs, [(-a, {j: -b for j, b in c.items()}) for a, c in inputs]])
        left, pos, neg = [], [], []
        for a, c in inputs:
            i = len(terms)
            pos.append(i)
            neg.append(i+1)
            back = {j: -b for j, b in c.items()}
            terms.append([(0, {}), (a, c | {u: -gamma, lo: 1-gamma})])
            terms.append([(0, {}), (-a, back | {u: gamma, lo: gamma-1})])
            # Negated left clamp and right clamp of (3).
            terms.append([(-a, back), (0, {lo: 1, i+1: -1/RHO})])
            terms.append([(a, c), (0, {u: 1, i: -1/RHO})])
            left.append((0, {i+2: -1}))
        return left, pos, neg

    left, p, q = split_terms(root, FRACTIONS[1])
    _, r, s = split_terms(left, FRACTIONS[0])
    terminal = len(terms)
    for i in I:
        terms.append([(0, {p[i]: -1, r[i]: -1}), (0, {p[i]: -1, s[i]: -1}),
                      (0, {q[i]: -1})])
    assert sum(map(len, terms)) == 2*10*len(I) + M*len(I)
    values = []
    deficit = []
    for options in terms:
        readings = [a + sum(v*values[j] for j, v in c.items()) for a, c in options]
        values.append(max(readings))
        deficit.append([values[-1]-a for a in readings])
    for i in I:
        assert values[terminal+i] == 0
        assert deficit[terminal+i] == [c[i] for _, c in cols]

    # Independent bounds from absolute coefficients.
    B, U = [K]*len(terms), [K]*len(terms)
    for i in reversed(range(terminal)):
        h = sum(U[j]*max(abs(c.get(i, 0)) for _, c in terms[j])
                for j in range(i+1, len(terms)))
        B[i], U[i] = 1+h, 1+2*h
    support = sum(a*b for a, b in zip(B, values, strict=True))
    count = 0
    for j in range(-1, 3**len(I)):
        # Include every assignment on terminals. Select a mix of attaining,
        # nonattaining and tied options on the other terms.
        mass = B.copy()
        direct = paid = leaves = 0
        for i in reversed(range(len(terms))):
            assert 1 <= mass[i] <= U[i]
            if j == -1:
                e = deficit[i].index(0)
            elif i >= terminal:
                e = j // (3**(i-terminal)) % 3
                leaves += K*cols[e][1][i-terminal]
            elif j % 3 == 0:
                e = deficit[i].index(0)
            else:
                e = (j+i) % len(terms[i])
            a, c = terms[i][e]
            direct += a*mass[i]
            paid += deficit[i][e]*mass[i]
            for l, v in c.items():
                mass[l] += mass[i]*v
        assert support-direct == paid >= leaves
        if j == -1:
            assert direct == support
        elif j % 3 == 0:
            assert paid == leaves
        count += 1
    assert all(min(v) == 0 for v in deficit)
    return count


def replacement():
    # No need to simulate indicators for every assignment separately.
    # Every actual leaf pattern at a column gives one of these binary lists.
    bits = list(product(range(2), repeat=len(I)))
    count = 0
    for a, b in product(MASKS, bits):
        err = [abs(a[i]-b[i]) for i in I]
        for y in bits:
            j, l = (sum(m[i]*y[i] for i in I) for m in (a, b))
            pairs = [err[i]+err[h]+(a[i]*a[h]-b[i]*b[h])*y[i]*y[h] for i, h in PAIRS]
            assert min(pairs) >= 0
            for s, t in product(range(2), repeat=2):
                single = [err[i]+(s-t)*(a[i]-b[i])*y[i] for i in I]
                true = t*(1-s)+(s-t)*j+j*(j-1)//2
                trial = t*(1-s)+(s-t)*l+l*(l-1)//2
                assert min(single) >= 0 and min(true, trial) >= 0
                assert true+len(I)*sum(err) == trial+sum(single)+sum(pairs)
                count += 1
    return count


if __name__ == "__main__":
    tiny = F(1, 2**60)
    uniform = (F(1, 3),)*3
    tests = [uniform, (tiny, tiny*tiny, 1-tiny-tiny*tiny), (F(0), F(0), F(1))]
    rows = assignments = 0
    for matches in combinations(MASKS, 3):
        if not all(sum(m[i] for m in matches) == 1 for i in I):
            continue
        for weights in tests:
            row = list(zip(matches, weights, strict=True))
            count, _, _, _ = margins(row)
            rows += 1
            assignments += count
    assert rows == 45
    special = [(MASKS[PAIRS.index(a)], w)
               for a, w in zip(((0, 1), (2, 3), (4, 5)), uniform, strict=True)]
    _, scores, columns, indices = margins(special)
    assert indices == [2, 1]  # First fraction tied an interior score.
    print("rows", rows, "assignments", assignments, "lift columns", triangular(scores, columns),
          "replacement entries", replacement())
