"""Exact checks for the two constants and unrestricted row boxes. Standard library."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, factorial as fac, lcm, perm, prod


@cache
def integral(d, n):
    """Expanding around u=0 and around u=1 must give the same rational."""
    left = sum(Q(comb(n, k)*(-1)**k * 2**(n-k), d+k) for k in range(n+1))
    right = sum(Q(comb(n, k), d*comb(d+k, k)) for k in range(n+1))
    assert left == right
    m = n+d
    assert left*d*comb(m, n) == sum(comb(m, j) for j in range(n+1))
    return right


def A(m, n):
    return n*n*m*integral(m-n, n)


def unmerged(m, n):
    """Exact cost after discarding contradictory products only."""
    d = m-n
    return (m*integral(d, n) + n*comb(m, 2)*integral(d, n-1)
            + (m*comb(n, 2)*integral(d, n-2) if n > 1 else 0))


def upper(m, n):
    """Mark each pair by the *last* one and an earlier one on its line."""
    d = m-n
    def cell(i, j):
        return 1 << (i*n+j)

    rows = [sum(cell(i, j) for j in range(n)) for i in range(m)]
    cols = [sum(cell(i, j) for i in range(m)) for j in range(n)]
    terms = [(0, row, 1) for row in rows]
    for i in range(m):
        for j, k in combinations(range(n), 2):
            terms.append((cell(i, j) | cell(i, k), sum(cell(i, l) for l in range(k+1, n)), -1))
    for j in range(n):
        for i, k in combinations(range(m), 2):
            terms.append((cell(i, j) | cell(k, j), sum(cell(l, j) for l in range(k+1, m)), 1))
    assert len(terms) == m + n*comb(m, 2) + m*comb(n, 2)
    denominators = [d*comb(d+h, h) for h in range(n+1)]
    unit = lcm(*denominators)
    values = [0]*(1 << (m*n))
    total = 0
    count = 0
    for selected in range(1 << n):
        h = selected.bit_count()
        extra = sum(mask for j, mask in enumerate(cols) if selected >> j & 1)
        for yes, no, sign in terms:
            if yes & (no | extra):
                continue
            weight = sign * (-1)**h * (unit // denominators[h])
            total += abs(weight)
            count += 1
            free = (len(values)-1) ^ (yes | no | extra)
            sub = free
            while True:
                values[yes | sub] += weight
                if not sub:
                    break
                sub = (sub-1) & free
    assert min(values) == max(values) == unit
    assert Q(total, unit) == unmerged(m, n)
    print("cube", m, n, "boards", len(values), "terms", count, "mass", Q(total, unit))


def scaled_total(m, n, D):
    """Total map weight scaled by D^m, counted by matching size."""
    return sum((-1)**(n-k)*comb(n, k)*perm(m, k)*fac(m-k-1)*D**k*n**(m-k)
               for k in range(n+1))


def parameters():
    tests = set()
    for n in (*range(1, 21), 32, 64, 100):
        for m in (n+1, n+2, 2*n-1, 2*n, 2*n+1, 3*n, 3*n+1, 10**6*n):
            if m <= n or (m, n) in tests:
                continue
            tests.add((m, n))
            D = min(m, 2*n)
            target = A(m, n)
            assert unmerged(min(m, 3*n), n) <= 6*target
            assert target >= n*n
            # The integrated total has a factorial too large to build at large m.
            tail = sum(comb(m, j)*n**(m-j)*(D-n)**j for j in range(n+1)) if m <= 3*n else None
            if tail is not None:
                assert scaled_total(m, n, D) == tail*fac(m-n-1)*fac(n)
                assert scaled_total(m, n, D)*2**m >= D**m*fac(m)*integral(m-n, n)
            assert n*n*(2*D+m-1) <= 3*(m-1)*D**2
            for h in range(n+1):
                assert 4*(h*(D-h)**2 + (m-h)*h*h) <= m*D**2
    print("exact parameter checks", len(tests))


@cache
def atom(counts, D):
    """Count subsets of rows with distinct images in a given word."""
    n, m = len(counts), sum(counts)
    choices = [1]
    for c in counts:
        choices = [a + c*b for a, b in zip(choices+[0], [0]+choices, strict=True)]
    return sum((-1)**(n-k)*ways*fac(m-k-1)*D**k for k, ways in enumerate(choices))


def tensor_sums(m, n, D):
    """Start with every ordered tuple of singleton masks, then sum on each
    axis separately. The result contains all ordered boxes, without quotienting.
    """
    def weight(word):
        return atom(tuple(sorted(word.count(j) + 2*(j == 0) for j in range(n))), D)

    N = m-2
    values = [weight(w) for w in product(range(n), repeat=N)]
    size = 1 << n
    for i in range(N):
        stride = n**(N-i-1)
        out = [0]*(size**(i+1)*stride)
        for start in range(0, len(values), n*stride):
            dest = (start // n)*size
            for mask in range(1, size):
                bit = mask & -mask
                base = dest+(mask-bit)*stride
                extra = start+(bit.bit_length()-1)*stride
                for j in range(stride):
                    out[dest+mask*stride+j] = out[base+j]+values[extra+j]
        values = out
    return values


def ryser(rows):
    """Ordinary permanent by inclusion-exclusion. Also check its squared norm bound."""
    N = len(rows)
    value = 0
    for subset in range(1 << N):
        where = [i for i in range(N) if subset >> i & 1]
        value += (-1)**(N-len(where))*prod(sum(row[i] for i in where) for row in rows)
    assert value**2*N**N <= fac(N)**2*prod(sum(x*x for x in row) for row in rows)
    return value


def boxes(m, n):
    N, d, D = m-2, m-n, min(m, 2*n)
    weight = scaled_total(m, n, D)
    assert weight == sum(atom(tuple(sorted(w.count(j) for j in range(n))), D)
                         for w in product(range(n), repeat=m))
    sums = tensor_sums(m, n, D)
    size = 1 << n
    slots = []
    for mask in range(size):
        h = mask.bit_count()
        slots.append(tuple(D*((mask >> i) & 1)-h for i in range(n))+(h,)*d)

    @cache
    def via_permanents(masks):
        if masks and masks[0] == 0:
            return 0
        def z(exclude):
            return ryser([tuple(x for j, x in enumerate(slots[mask]) if j not in exclude)
                          for mask in masks])
        B = [z((j, n)) for j in range(n)]
        full = z((n, n+1)) if d >= 2 else 0
        return 2*D*B[0] + (d-1)*full - sum(B)

    peak = 0
    for masks, value in zip(product(range(size), repeat=N), sums, strict=True):
        # Only the independent permanent computation caches repeated row orders.
        assert value == via_permanents(tuple(sorted(masks))), (m, n, masks, value)
        peak = max(peak, abs(value))
    assert peak > 0 and weight > 0
    # Rational sanity checks. The proof retains the factor e.
    assert 36*weight >= peak*A(m, n)
    assert weight <= peak*unmerged(m, n)
    print("maps", m, n, "ordered boxes", len(sums), "mass/peak", Q(weight, peak))


def skew():
    """Pin two rows at hole zero. The remaining rows have the same h choices
    excluding zero. Count partial matchings instead of enumerating words.
    """
    m, n, h = 31, 30, 24
    N = m-2
    for D in (2*n, m):
        value = sum((-1)**(n-k)*comb(h, k)*perm(N, k)*D**k*h**(N-k)
                    * (fac(m-k-1)-2*D*fac(m-k-2)) for k in range(h+1))
        # Identical rows give products of slot values in every permutation.
        G = (D-h)**h * (-h)**(n-h)
        check = fac(N) * (2*D*(G//(-h)) - h*(G//(D-h)) - (n-h)*(G//(-h)))
        assert value == check
        ratio = Q(scaled_total(m, n, D), abs(value))/A(m, n)
        if D == 2*n:
            assert 72*ratio < 1
        else:
            assert 24*ratio > 1
        print("skew", m, n, "D", D, "single box ratio to A", ratio)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    parameters()
    skew()
    for pair in ((2, 1), (5, 1), (3, 2), (4, 2), (6, 2), (4, 3), (5, 3), (5, 4)):
        upper(*pair)
    for pair in ((2, 1), (5, 1), (3, 2), (4, 2), (8, 2), (4, 3), (5, 3),
                 (6, 3), (7, 3), (8, 3), (5, 4), (6, 4), (7, 4)):
        boxes(*pair)
