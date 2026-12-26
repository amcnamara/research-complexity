"""Independent upper lists including one deterministic translation per plane."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import ceil, comb, isqrt, prod

D = {0, 1, 2, 4}
A = {0, 3, 5, 6}
stats = Counter()


def window(n, length, radius):
    """Inclusive interval with |2i-length| <= 2 radius sqrt(n)."""
    z = isqrt(4 * radius**2 * n)
    return max(0, (length-z+1)//2), min(length, (length+z)//2)


@cache
def group(n, rows, rhs, radius):
    # All rows within one of these particular labels are disjoint.
    assert sum(row.bit_count() for row in rows) == sum(rows).bit_count()
    choices = []
    for r, b in zip(rows, rhs, strict=True):
        length = n*r.bit_count()
        lo, hi = window(n, length, radius)
        choices.append([(i, comb(length, i)) for i in range(lo, hi+1) if i % 2 == b])
    items = [(prod(w for _, w in t), tuple(i for i, _ in t)) for t in product(*choices)]
    total = sum(w for w, _ in items)
    full = 1 << (n*sum(rows).bit_count() - len(rows))
    assert 0 < total <= full
    assert len(items) <= (isqrt(4*radius**2*n)+1)**len(rows)
    return sorted(items, reverse=True), total, full


def mix_part(mass, rows, shift, items, total):
    # Each entry of the flattened list is (weight, rows, flipped blocks, counts).
    return [(mass*w/total, rows, shift, y) for w, y in items]


def fixed_list(n, support):
    groups = [((7,), (0,))] if support == A else [((1, 2), (0, 0)), ((3, 4), (1, 0))]
    labels = []
    for rows, rhs in groups:
        items, v, full = group(n, rows, rhs, 40)
        assert 1 - F(v, full) <= F(24, 6400)
        labels.extend(mix_part(F(1, len(groups)), rows, 0, items, v))
    return labels


def triple_odd(n):
    """Number of retained words in parity cell 111, using prefix sums."""
    lo, hi = window(n, 3*n, 4)
    prefix = [0]
    odd = range(1, n+1, 2)
    b = [comb(n, i) for i in range(n+1)]
    for i, w in enumerate(b):
        prefix.append(prefix[-1] + (w if i % 2 else 0))

    def below(i):
        return prefix[max(0, min(n+1, i))]
    return sum(b[i]*b[j]*(below(hi-i-j+1) - below(lo-i-j)) for i in odd for j in odd)


@cache
def base(n):
    planes = []
    ratios = [F(0)]*8
    outside = F(0)
    for row in (1, 2, 4, 7):
        bit = int(row == 7)
        items, v, full = group(n, (row,), (bit,), 4)
        assert F(v, full) >= F(7, 8)
        for c in D:
            if (c & row).bit_count() % 2 == bit:
                ratios[c] += F(full, 4*v)
        shift = 0
        if row == 7:
            bad = triple_odd(n)
            singleton = (v - bad)//3
            assert 3*singleton + bad == v
            if bad > singleton:
                shift = 3  # flip the first sign of each of blocks 1 and 2
                stats["chosen flips"] += 1
            outside += F(singleton if shift else bad, 4*v)
            if n == 9:
                assert 4*bad-v == 24 and v == (1 << 26)-28
                assert F(3, 16) + F(bad, 4*v) == F(1, 4) + F(3, 2*v)
        else:
            outside += F(1, 16)
        planes.extend(mix_part(F(1, 4), (row,), shift, items, v))
        stats["positive plane tails"] += int(v < full)
    assert max(ratios) <= F(6, 7) and outside <= F(1, 4)
    return planes, outside


def transition(n, delta):
    assert 0 <= delta <= F(1, 256)
    planes, outside = base(n)
    a = 4*delta + F(1, 128*n)
    items, v, full = group(n, (1, 2), (0, 0), 4)
    assert 0 < a <= F(3, 128) and 2*v >= full
    k = ceil(32*a*len(items))
    assert 1 <= k <= len(items)
    selected = sum(w for w, _ in items[:k])
    mu = F(selected, full)
    assert mu >= 16*a
    assert (1-a)*F(6, 7) + 2*a/mu < 1
    assert (1-a)*outside + F(1, 512*n) <= F(1, 4) - delta
    stats["window certificates"] += 1
    return [(w*(1-a), rows, shift, y) for w, rows, shift, y in planes] + mix_part(
        a, (1, 2), 0, items[:k], selected)


# Lower bounds on the finite mixture density relative to fair signs.
GRID = 1 << 96


@cache
def normal(length, center, strength):
    # Denominator of the individual row, made integral by one common shift.
    offset = strength * max(center, length-center)**2
    scores = tuple(offset-strength*(k-center)**2 for k in range(length+1))
    return scores, sum(comb(length, k) << e for k, e in enumerate(scores))


def densities(n, labels):
    strength = 3*n + 10 + (n-1).bit_length()
    assert sum(w for w, *_ in labels) == 1
    tables = defaultdict(Counter)
    for w, rows, shift, y in labels:
        lengths = [n*r.bit_count() for r in rows]
        assert shift == 0 or (rows == (7,) and shift == 3)
        assert w > 0
        norms = [normal(l, k, strength) for l, k in zip(lengths, y, strict=True)]
        z = prod(v for _, v in norms)
        weight_inside = prod(comb(l, k) << entry[0][k]
                             for l, k, entry in zip(lengths, y, norms, strict=True))
        assert 0 < (z-weight_inside)*1024*n <= z
        values = tables[rows, shift]
        den = z*w.denominator
        num = w.numerator*GRID << sum(lengths)
        for t in product(*(range(l+1) for l in lengths)):
            e = sum(entry[0][x] for entry, x in zip(norms, t, strict=True))
            if num.bit_length()+e >= den.bit_length():
                values[t] += (num << e) // den
    return tables


@cache
def bins(n, flipped):
    if not flipped:
        return [(j, j, comb(n, j)) for j in range(n+1)]
    # A designated sign flip maps j to j+1 or j-1 according to that sign.
    return [(j+s, j+1-s, comb(n-1, j)) for j in range(n) for s in (0, 1)]


def finite(n, labels, support, eps, *, should_fail=False):
    tables = densities(n, labels)
    flipped = any(shift for _, shift in tables)
    total = 0
    overlap = 0
    for x, y, z in product(bins(n, flipped), bins(n, flipped), bins(n, False)):
        a, b, c = x[0], y[0], z[0]
        mass = x[2]*y[2]*z[2]
        total += mass
        if a % 2 + 2*(b % 2) + 4*(c % 2) not in support:
            continue
        rows = {1: a, 2: b, 3: a+b, 4: c, 7: a+b+c}
        density = 0
        for (keys, shift), entries in tables.items():
            t = (x[1]+y[1]+c,) if shift else tuple(rows[j] for j in keys)
            density += entries[t]
        overlap += mass * min(2*GRID, density)
    assert total == 1 << (3*n)
    upper = 1 - F(overlap, total*GRID)
    lower = upper - F(len(labels), GRID)
    # At each word each label lost less than one grid unit of density.
    if should_fail:
        assert lower > eps
        stats["finite failures without correction"] += 1
    else:
        assert upper <= eps
        stats["certified finite lists"] += 1
    stats["finite labels"] += len(labels)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in (1, 2, 3, 5, 9, 10, 13, 17, 24, 32, 34, 47, 64, 99, 127, 256, 511):
        for delta in (F(), F(1, 512*n), F(1, 256), F(1, 768*isqrt(n))):
            labels = transition(n, delta)
            if n <= 17 or n == 34:
                finite(n, labels, D, F(1, 4)-delta)
        if n <= 17 or n == 34:
            for support in (D, A):
                finite(n, fixed_list(n, support), support, F(1, 100))
    for n in (9, 34):
        uncorrected = [(w, rows, 0, y) for w, rows, _, y in base(n)[0]]
        finite(n, uncorrected, D, F(1, 4), should_fail=True)
    print(dict(stats))


if __name__ == "__main__":
    main()
