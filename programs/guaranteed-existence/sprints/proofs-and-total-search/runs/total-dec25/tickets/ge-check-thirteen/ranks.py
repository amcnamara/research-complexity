"""Independent integer reconstruction of (31)–(39).
d[a] stores m! times the ordered-star value. w[r] stores the
unnormalized permutation weight for the sorted marked ranks r.
"""

from collections import Counter
from itertools import combinations, product
from math import comb, factorial, prod


def sizes(m, i):
    # Positive sizes with sum <= m, via positions of the cuts.
    for ends in combinations(range(1, m+1), i):
        yield tuple(x-y for x, y in zip(ends, (0,) + ends))


def eligible(a, k):
    for d in range(min(k, len(a))):
        for x in combinations(range(len(a)), d):
            if sum(a)-sum(a[j] for j in x) <= 1 << (k-d):
                yield x


def placements(m, a):
    """Count by assigning leaves from right to left. Return the number
    of assignments with indistinguishable leaves and free labels."""
    limits = []
    tail = 0
    for h in reversed(a):
        tail += h
        limits.append(m-tail)
    for r in combinations(range(m), len(a)):
        ways = 1
        for p, lim, h in zip(reversed(r), limits, reversed(a)):
            if p > lim:
                break
            ways *= comb(lim + h - 1 - p, h - 1)
        else:
            yield r, ways


def invert(m, a, value, w):
    # Expand the monomial in y by y_0=z_0 and y_j=z_j-z_{j-1}.
    for left in product(*(range(h) for h in a)):
        offset = m - sum(a)
        mult = value
        ranks = []
        for h, b in zip(a, left):
            ranks.append(offset+b)
            offset += h
            mult *= (-1)**b * comb(h-1, b)
        w[tuple(ranks)] += mult


def arrays(m, k):
    assert k >= 2 and m >= (1 << (k+1)) - 1
    d = {(): factorial(m)}
    w = Counter({(): 1})
    checks = Counter()
    for i in range(1, m+1):
        for a in sizes(m, i):
            checks["tuples"] += 1
            d[a] = 0
            options = list(eligible(a, k))
            if not options:
                continue
            # Direct rank summation for EVERY eligible mark set.
            totals = [0]*len(options)
            for r, count in placements(m, a):
                for idx, x in enumerate(options):
                    totals[idx] += count * w[tuple(r[j] for j in x)]
            checks["choices"] += len(options)
            checks["ties"] += len(options) > 1
            assert len(set(totals)) == 1
            scale = factorial(m-sum(a))*prod(factorial(h-1) for h in a)
            d[a] = totals[0]*scale
            if totals[0]:
                assert m-sum(a) >= (1 << (k+1-min(i, k)))-1
                invert(m, a, totals[0], w)
        # All weights with i marks have now been computed.
        if i <= k:
            assert sum(w[r] for r in combinations(range(m), i)) == comb(m, i)
            for rest in combinations(range(m), i-1):
                for l, h in zip((-1,) + rest, rest + (m,)):
                    for j in range(1 << (k+1-i)):
                        diff = sum((w[tuple(sorted(rest + (p,)))] - w[rest])*comb(p, j)
                                   for p in range(l+1, h))
                        assert diff == 0
                        checks["moments"] += 1
        for r in combinations(range(m), i):
            if w[r]:
                assert r[0] >= (1 << (k+1-min(i, k)))-1
    return d, w, checks


def merges(d, a, pos):
    old = list(a[:pos] + a[pos+1:])
    left, right = old.copy(), old.copy()
    if pos:
        left[pos-1] += a[pos]
    if pos < len(old):
        right[pos] += a[pos]
    return d[tuple(left)], (d[tuple(right)] if pos < len(old) else 0)


def audit(m, k):
    d, w, checks = arrays(m, k)
    example = None
    for a, value in d.items():
        i = len(a)
        if a and (m <= 8 or i <= k):
            scale = factorial(m-sum(a))*prod(factorial(h-1) for h in a)
            assert value == scale*sum(t*w[r] for r, t in placements(m, a))
            checks["roundtrips"] += 1
        assert abs(value)*prod(a) <= (1 << i)*factorial(m)
        for pos, size in enumerate(a):
            l, r = merges(d, a, pos)
            error = size*value - l + r
            if i <= k and size <= 1 << (k+1-i):
                checks["exact"] += 1
                assert not error
            if size == 1:
                checks["units"] += 1
                if error:
                    checks["nonzero"] += 1
                    assert not list(eligible(a, k))
                    example = example or (a, pos+1, error)
                assert abs(error) * 2**(k*(k+1)//2) <= factorial(m)*2**i*i**k
    print("m, k", m, k, dict(checks), "first scaled nonzero", example,
          "rank extrema", min(w.values()), max(w.values()))


if __name__ == "__main__":
    audit(7, 2)
    audit(8, 2)
    audit(15, 3)
