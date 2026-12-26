"""Independent finite tests for the product, color and fixed-list estimates."""

from collections import Counter
from fractions import Fraction as Q
from math import ceil, comb, factorial, perm


def upsets(n):
    # Split on the last bit. The low slice must be contained in the high one.
    families = [0, 1]
    for i in range(n):
        families = [lo | (hi << (1 << i)) for lo in families for hi in families
                    if not lo & ~hi]
    return families


def avoidance(H, n, a):
    """Numerators over 4^n of avoiding H given every possible forced set."""
    f = [1 - ((H >> I) & 1) for I in range(1 << n)]
    for i in range(n):
        bit = 1 << i
        # At entry I, I | bit has yet to change unless the bit is forced.
        for I in range(1 << n):
            f[I] = (4-a) * f[I] + a * f[I | bit]
    worst = [4**n] * (n+1)
    for I, v in enumerate(f):
        worst[I.bit_count()] = min(worst[I.bit_count()], v)
    return worst


def scale(n, alpha, delta):
    return 256 * (n.bit_length() + (ceil(4/delta)-1).bit_length()) / alpha


def challenge_tests(n, families):
    stats = Counter()
    epsilon = Q(1, 2**20)
    rates = (Q(1, 3), 1-Q(1, 4096), Q(1))
    for H in families:
        by_size = Counter(i.bit_count() for i in range(1 << n) if H >> i & 1)
        for a in (1, 2, 3, 4):
            avoid = avoidance(H, n, a)
            w = 4**n
            for h in range(1, n+2):
                w = min(w, avoid[h-1])
                if not w:
                    continue
                # For any fixed H, the best limiting mean with bad values
                # below delta/2 is p + (1-p) delta/2. Approach that limit.
                p = Q(w, 4**n)
                delta = 2*p/(1+p) * (1-epsilon) if H else Q(1)
                low = delta/2 * (1-epsilon)
                assert low < delta/2 and p + (1-p)*low >= delta
                assert not H or min(by_size) >= h
                k = scale(n, Q(a, 4), delta)
                assert k > 1
                for z in (Q(0), *(r/k for r in rates), Q(1)):
                    m, d = z.numerator, z.denominator
                    num = sum(c * m**j * (d-m)**(n-j) for j, c in by_size.items())
                    bound = (k*z)**h
                    assert num * bound.denominator <= bound.numerator * d**n
                    stats["rates"] += 1
                stats["admissible"] += 1
                stats["nonempty"] += bool(H)
    print("Five labels", dict(stats))


def large_examples():
    # F is 1 outside failure and zero inside it. Alpha is one half.
    # All the shared labels plus any one of the other labels are bad.
    s, m = 11, 2048
    delta = Q(1, 2**m)
    k = scale(s+m, Q(1, 2), delta)
    assert k.denominator == 1
    # Without the full core, avoidance has probability at least one half.
    # Forcing the core uses the entire allowance and leaves m fair bits.
    d = 4 * int(k)
    assert 4**(s+1) * (d**m - (d-1)**m) <= d**(s+m)
    print("Shared core", s, "petals", m, "kappa", k)

    # Failure is containing any full disjoint block. For a fixed total
    # number of forced positions, merging two loads minimizes avoidance.
    h, m = 12, 16384
    q = 2**h
    for i in range(h):
        for j in range(h-i):
            assert (q-2**i)*(q-2**j) >= (q-1)*(q-2**(i+j))
    assert 128 * (q-1)**(m-1) >= 2 * q**(m-1)
    k = scale(h*m, Q(1, 2), Q(1, 128))
    assert k.denominator == 1
    k = int(k)
    assert comb(h*m, h) > k**h  # Counting all h-sets is insufficient.
    d = (4*k)**h
    total = d**m
    assert 4**h * (total - (d-1)**m) <= total
    print("Disjoint blocks", m, "labels", h*m, "kappa", k)


def root_ceiling(value, t):
    lo, hi = 0, 1
    while hi**t < value:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**t >= value:
            hi = mid
        else:
            lo = mid
    return hi


def palette(k, g, t):
    # The series tail after term N is less than 1/(N*N!).
    N = 100
    lower = sum(Q(1, factorial(j)) for j in range(N+1))
    upper = lower + Q(1, N*factorial(N))

    def rounded(e):
        return root_ceiling((g*k)**t * (2*e*k)**g, t)

    b = rounded(lower)
    assert b == rounded(upper) and b >= g
    assert 2**g * comb(b, g) * (k*g)**(g+t) <= b**(g+t)
    return b


def partitions(n):
    # Canonical color names in order of first occurrence.
    if n == 0:
        yield ()
    else:
        for x in partitions(n-1):
            for a in range(max(x, default=-1)+2):
                yield x + (a,)


def colors(n, families):
    # One value on H and one off it. With no bad set of size < h, every
    # forced challenge survives when there are no other sampled labels.
    alpha, delta = Q(1, 4), Q(1, 8)
    assert (1-alpha)**n >= delta
    k = scale(n, alpha, delta)
    assert k.denominator == 1
    k = int(k)
    parts = list(partitions(n))
    assert len(parts) == 52
    stats = Counter()
    for g in range(1, n):
        # A map fails iff some bad set uses at most g different colors.
        # Count that map once, even when many color choices witness failure.
        marks = []
        for c in parts:
            colors_used = [len({c[i] for i in range(n) if X >> i & 1})
                           for X in range(1 << n)]
            mask = sum(1 << X for X, used in enumerate(colors_used) if used <= g)
            marks.append((mask, len(set(c))))
        for t in range(1, n-g+1):
            b = palette(k, g, t)
            total = b**n
            counts = [(M, perm(b, j)) for M, j in marks]
            assert sum(w for _, w in counts) == total
            short = sum(1 << X for X in range(1 << n) if X.bit_count() < g+t)
            for H in families:
                if H & short:
                    continue
                failed = sum(w for mask, w in counts if H & mask)
                assert 2**g * failed <= total
                assert 2**n * failed**(n+1) < total**(n+1)
                stats["families_with_parameters"] += 1
                stats["nonzero_risk"] += failed > 0
    for g, t in [(1, 64), (3, 17), (17, 3), (16, 1)]:
        palette(k, g, t)
    print("Map and list counts", dict(stats), "partitions", len(parts))


if __name__ == "__main__":
    families = upsets(5)
    assert len(families) == len(set(families)) == 7581
    challenge_tests(5, families)
    large_examples()
    colors(5, families)
