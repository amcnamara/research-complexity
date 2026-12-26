"""Finite controls for one-weight pivotal counts and the repair margin."""
from itertools import permutations, product
from math import comb, isqrt

FULL = 15
LABELS = (1, 2, 4, 8)
GROUPS = (3, 12)


def monotone_tables():
    for table in range(1 << 16):
        values = tuple((table >> x) & 1 for x in range(16))
        if all(values[x] <= values[x | i] for x in range(16) for i in LABELS):
            yield values


def widths(values):
    # All maximal zeros are needed for the worst-case bound.
    zeros = [FULL ^ x for x in range(16)
             if not values[x] and all(values[x | i] for i in LABELS if not x & i)]
    z = max([1] + [c.bit_count() for c in zeros])
    h = max([1] + [sum(bool(c & g) for g in GROUPS) for c in zeros])
    return z, h


def revealed_bits(values, x):
    count = 0
    for order in permutations(LABELS):
        unseen = FULL
        for i in order:
            unseen ^= i
            if not values[(x & ~i) | unseen]:
                assert x & i
                count += 1
    return count


def revealed_lengths(values, x):
    # Conditional on x, list every consistent choice of within-group
    # permutations, then both orders of the groups.
    orders = []
    for g in GROUPS:
        words = []
        for i, j in permutations(b for b in LABELS if b & g):
            chain = (0, i, i | j)
            if x & g in chain:
                words.append(chain)
        orders.append(words)
    count = trials = 0
    for chains in product(*orders):
        for perm in permutations(range(2)):
            trials += 1
            top = FULL
            for j in perm:
                top &= ~GROUPS[j]
                predicted = next(u for u in chains[j] if values[top | u])
                count += int(predicted == x & GROUPS[j])
                top |= x & GROUPS[j]
    return count, trials


def pivotal():
    tables = cases = 0
    for values in monotone_tables():
        tables += 1
        z, h = widths(values)
        freq = [0]*5
        for x in range(16):
            if not values[x]:
                continue
            cases += 1
            pivots = [i for i in LABELS if x & i and not values[x ^ i]]
            freq[len(pivots)] += 1
            assert z * revealed_bits(values, x) >= 24*len(pivots)
            count, trials = revealed_lengths(values, x)
            # A pivotal label has probability at least 1/2 to be last
            # among the present labels of its group.
            assert 2*h*count >= trials*len(pivots)
        for j in range(1, 5):
            assert sum(freq[j:])**z <= 2**(4*z-j)
    assert tables == 168 and cases == 1344
    return tables, cases


def margins():
    count = 0
    for c, den in [(1, 3), (1, 1), (3, 2), (10, 1), (25, 2)]:
        q = (64*(c+den)+den-1)//den
        for d in range(256, 5001):
            u = d//4
            a = 4*(c+den)*d//den
            t = a//2
            s = 2*(a+t)-1
            assert s <= 9*t and q*u > s+1
            # The endpoints cover both parities around the jump of d.
            for v in (d*d, d*d+1, (d+1)**2-2, (d+1)**2-1):
                assert isqrt(v) == d
                n, k = comb(v, 2), (v+1)//2
                m = v//(64*q)
                r, p = k-m*q, v-k-m*q
                half = v*v//1000
                assert (n+2)//3 - comb(k+m*q, 2) >= half
                assert r*p - comb(m, 2) - (2*n//3 - comb(k, 2)) >= half
                assert half-s-half//4 >= (half+1)//2
                count += 1
    return count


if __name__ == "__main__":
    print("increasing tables and high words", pivotal())
    print("integer margins", margins())
