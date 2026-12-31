"""Exact small controls for the paired rank and pivot bounds. No third-party dependencies."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def signs(n):
    return product((-1, 1), repeat=n)


def pivots(rows, weights):
    """Eliminate over the rationals. The earliest columns in weight order have priority."""
    base = {}
    for row in rows:
        v = list(row)
        while any(v):
            i = min((weights[i], i) for i, x in enumerate(v) if x)[1]
            if i not in base:
                base[i] = v
                break
            a, b = base[i][i], v[i]
            v = [a*x - b*y for x, y in zip(v, base[i])]
            scale = gcd(*v)
            if scale > 1:
                v = [x // scale for x in v]
    return set(base)


def rank(rows):
    return len(pivots(rows, [0]*len(rows[0]))) if rows else 0


def weighted(rows, costs):
    return sum(costs[i] for i in pivots(rows, costs))


def table(x, h, j, folded=True, mix=False):
    rows = [[] for _ in range(j)]
    for start in range(0, len(x), h):
        part = x[start:start+h]
        for a in signs(h):
            if folded and a[0] < 0:
                continue
            coef = int(a == part) - int(folded and tuple(-z for z in a) == part)
            for c in range(j):
                rows[c].extend(coef*int(c == k) for k in range(j))
    if mix:
        return [[w + sum(row) for w in row] for row in rows]
    return rows


def active(rows):
    return {i for row in rows for i, x in enumerate(row) if x}


def add_to(acc, v, mul):
    for i, x in enumerate(v):
        acc[i] += mul*x


def paired(h, b, j, y, mix=False):
    f = h-2
    d = b*f*j
    width = b*j*2**(h-1)
    singles = [[0]*width for _ in range(d)]
    all_rows = []
    for z in signs(b*f):
        for sign in (-1, 1):
            x = sum((z[a*f:a*f+f] + (sign*y[2*a], sign*y[2*a+1]) for a in range(b)), ())
            rows = table(x, h, j, mix=mix)
            all_rows.extend(rows)
            for r, w in enumerate(z):
                for c, row in enumerate(rows):
                    add_to(singles[r*j+c], row, w)
    return all_rows, singles


def check_union():
    h, b, j = 4, 3, 2
    f = h-2
    d = b*f*j
    words = [tuple(v for a in range(b) for v in ((-1 if a == t else 1),)*2)
             for t in range(b)]
    assert rank(words) == b
    for mix in (False, True):
        whole, stacked, seen = [], [], set()
        for t, y in enumerate(words, 1):
            rows, singles = paired(h, b, j, y, mix)
            here = active(rows)
            if t > 1:
                assert here == seen and singles == stacked[:d]
            fresh = rank([[x for i, x in enumerate(row) if i not in seen] for row in singles])
            assert fresh == (d if t == 1 else 0)
            whole.extend(rows)
            stacked.extend(singles)
            seen |= here
            assert rank(stacked) == d
            assert rank(whole) == j*(b*(2**f-1)+t)
            if not mix:
                assert len(seen) == j*b*2**f
            print("dense" if mix else "odd", t, "union, singleton, all, data",
                  len(seen), rank(stacked), rank(whole), d+j*t)

    # All ordered pairs of frozen words. Opposite words use identical spaces.
    h, b, j = 3, 2, 2
    d = b*(h-2)*j
    data = {y: paired(h, b, j, y) for y in signs(2*b)}
    total = 0
    for x, (old, prev) in data.items():
        seen = active(old)
        for y, (new, curr) in data.items():
            changes = sum(x[2*r]*x[2*r+1] != y[2*r]*y[2*r+1] for r in range(b))
            fresh = rank([[z for i, z in enumerate(row) if i not in seen] for row in curr])
            assert fresh == changes*j*(h-2) == rank(prev + curr)-d
            assert len(active(new) - seen) == changes*j*2**(h-2)
            total += fresh
    assert 2*total == len(data)**2*d
    print("independent pairs", len(data)**2, "mean fresh rank", Fraction(total, len(data)**2))


def check_pivots(h, b, j, folded, mix):
    m = h*b
    values = {x: table(x, h, j, folded, mix) for x in signs(m)}
    width = len(next(iter(values.values()))[0])
    uses = [0]*width
    for rows in values.values():
        for i in active(rows):
            uses[i] += 1
    costs = [Fraction(count, 2**m) for count in uses]
    fourier = {}
    for k in range(1, h+1, 2):
        for s in combinations(range(m), k):
            rows = [[0]*width for _ in range(j)]
            for x, mat in values.items():
                sign = prod(x[i] for i in s)
                for dst, row in zip(rows, mat):
                    add_to(dst, row, sign)
            fourier[s] = rows
    # No term involving two blocks occurs because each column is a sum over blocks.
    all_odd = sum(fourier.values(), [])
    high = sum((rows for s, rows in fourier.items() if len(s)>1), [])
    assert rank(all_odd) - rank(high) == m*j
    charge = weighted(all_odd, costs) - weighted(high, costs)
    local = 0
    for r in range(m):
        aliases = sum((rows for s, rows in fourier.items() if len(s)>1 and r in s), [])
        charge += weighted(aliases, costs)
        local += weighted(fourier[r,] + aliases, costs)
    factor = 2 if folded else 4
    assert m*j <= factor*local <= factor*charge
    if not mix:
        assert m*j == factor*charge
    print("folded, dense", folded, mix, "dimension, pivot bound, s", m*j, factor*charge, sum(costs))


if __name__ == "__main__":
    assert __debug__
    check_union()
    for fold, dense in product([False, True], repeat=2):
        check_pivots(3, 2, 2, fold, dense)
    check_pivots(4, 2, 2, True, False)
