"""Maximum degrees of the two mask projections, via low-bit carries."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, prod


@cache
def ways(ks, total):
    # The unfilled higher bits must supply the quotient after subtracting
    # this digit. Admissible low digits all have the same parity.
    if total < 0:
        return 0
    if not ks:
        return int(total == 0)
    k = ks[0]
    value = sum(comb(k, r)*ways(ks[1:], (total-r)//2)
                for r in range(total % 2, k+1, 2))
    assert value <= bound(ks)
    return value


def bound(ks):
    return 1 << sum(max(k-1, 0) for k in ks)


def degrees(m, t, changed):
    d = len(changed)
    unchanged = tuple(5-k for k in changed)
    cap = 1 << (d-2)
    offset = sum(k << j for j, k in enumerate(changed))
    rows, cols = Counter(), Counter()
    from_changed = {}
    edges = 0
    for x in range(1 << m):
        a, b = x & ~t, x & t
        # Solve directly for the changed and unchanged contributions.
        diff = x**2 - (x ^ t)**2
        if (diff + offset) % 2:
            continue
        e = (diff + offset)//2
        c = x**2 + cap - e
        nr, nc = ways(unchanged, c), ways(changed, e)
        if nr and nc:
            if t:
                assert from_changed.setdefault((b, e), a) == a
            rows[a, c] += nc
            cols[b, e] += nr
            edges += nr*nc
    # Recover the same edge total by both projections.
    assert edges == sum(ways(unchanged, c)*v for (_, c), v in rows.items())
    assert edges == sum(ways(changed, e)*v for (_, e), v in cols.items())
    left, right = max(rows.values(), default=0), max(cols.values(), default=0)
    assert left <= (1 << t.bit_count())*bound(changed)
    assert right <= (1 if t else 1 << m)*bound(unchanged)
    return edges, left*right


def check(m):
    d = 2*m+1
    # Independent count by inclusion-exclusion for bounded compositions.
    def compositions(u):
        return sum((-1)**j*comb(5,j)*comb(u-(j << d)+4,4)
                   for j in range((u >> d)+1))
    size = sum(compositions(x*x+(1 << (d-2))) for x in range(1 << m))
    assert 2**(m+4*d-16) <= size <= 2**(m+4*d)
    pairs = degree_sum = n = 0
    for changed in product(range(6), repeat=d):
        weight = prod(comb(5,k) for k in changed)
        for t in range(1 << m):
            count, charge = degrees(m,t,changed)
            pairs += weight*count
            degree_sum += weight*charge
            n += 1
    assert pairs == size*size
    assert degree_sum <= (3**m-1+2**m)*272**d
    print(m, n, size, pairs, degree_sum)


if __name__ == "__main__":
    for width in (1, 2):
        check(width)
