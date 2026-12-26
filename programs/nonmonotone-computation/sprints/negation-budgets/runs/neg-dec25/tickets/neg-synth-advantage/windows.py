"""Exact selector masses, majority margins and small residual label cubes."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, log2, sqrt
from random import Random


def selectors(j, m, rng):
    h = (512*j-1).bit_length()
    assert m % 2 == 0 and m >= 8*h
    mid = m//2
    lo = mid - min(m//(8*h), isqrt(m)//8)
    k = next(k for k in range(1, h+1)
             if comb(mid, k)*512*j <= comb(m, k))

    def mass(a):
        return F(sum(comb(m-a, w-a) for w in range(lo, mid+1) if a <= w), 1 << m)

    window, p = mass(0), mass(k)
    assert window**2 >= min(1, F(m, h*h))/1600
    assert 3*window/(8192*j) < p <= window/(512*j)
    # Independent, uniform subsets. Check the particular realization's pair sum.
    for retry in range(100):
        sets = [frozenset(rng.sample(range(m), k)) for _ in range(2*j)]
        totals = [sum(mass(len(a | b)) for l, b in enumerate(sets) if l != i)
                  for i, a in enumerate(sets)]
        if sum(totals) <= j*p/128:
            break
    else:
        raise AssertionError("no realization with the stated pair bound")
    kept = [a for a, t in zip(sets, totals) if t <= p/2][:j]
    assert len(kept) == j

    # Start with the probability that every indicated AND fires inside
    # the window. Invert the subset sums for exact activation patterns.
    prob = []
    for pat in range(1 << j):
        union = set()
        for i, a in enumerate(kept):
            if pat >> i & 1:
                union.update(a)
        prob.append(mass(len(union)))
    for i in range(j):
        for pat in range(1 << j):
            if not pat >> i & 1:
                prob[pat] -= prob[pat | (1 << i)]
    assert sum(prob) == window and min(prob) >= 0
    single = [prob[1 << i] for i in range(j)]
    assert all(p/2 <= x <= p for x in single)
    overflow = (1-F(comb(m, mid), 1 << m))/2
    rho = overflow + window - prob[0] - sum(single)

    gamma = F(1, j)  # test odd list sizes
    den = 1
    while den*p*j*gamma < 64:
        den *= 2

    def rounded(x):
        return F((den*x).__floor__(), den)

    r0 = rho + p*j/4
    t = rounded((1-r0)/(2-r0))
    actual = [a*rounded(p/(2*a)) for a in single]
    for bits in product(range(2), repeat=j):
        w = rho + sum(v*x for v, x in zip(bits, actual))
        signed = (2*(t+(1-t)*w/2)-1) * (1 if 2*sum(bits) > j else -1)
        assert signed >= p*j*gamma/16
        assert signed**2 >= gamma**2*min(1, F(m, h*h))/(1 << 42)
    return 1 << j, retry


def residuals(depth, n, labels):
    counts = 0
    for h in range(4):
        # Monotone in the tape, with a fixed positive function as each label.
        nbr = [[r ^ (1 << i) for i in range(h) if r >> i & 1] for r in range(1 << h)]

        def extend(prefix):
            r = len(prefix)
            if r == len(nbr):
                yield prefix
                return
            for label in labels:
                if all(prefix[u] & ~label == 0 for u in nbr[r]):
                    yield from extend(prefix + [label])

        for seq in extend([]):
            freq = Counter(seq)
            ent = sum(a*(h-log2(a)) for a in freq.values()) / len(seq)
            diff = total = 0
            for r, prev in enumerate(nbr):
                for u in prev:
                    diff += seq[u] != seq[r]
                    total += (seq[u] ^ seq[r]).bit_count()
            sensitivity = 2*total / (len(seq)*(1 << n))
            assert ent <= 2*diff/len(seq) + 1e-12
            assert diff*(1 << n) <= total*(1 << depth)
            assert sensitivity <= sqrt(h) + 1e-12
            assert len(freq) <= ((1 << depth)+1)*comb(h, h//2)
            counts += 1
    return counts


def ballot_lists():
    count = 0
    for r in (1, 3, 8):
        for m, d in ((1, 1), (3, 2), (7, 4), (8, 3)):
            z = (r+d-1)//d
            # Two private seeds and one extra positive term.
            u, v = 2*z*m, r+2*z*d
            for (w, f), (w2, f2), extra in product(
                    product(range(m+1), range(2)), product(range(m+1), range(2)), range(2)):
                def tally(a, bit):
                    return m-a + sum(1 if a > i else bit if a >= i-d+1 else 0
                                     for i in range(m+d))

                yes = extra*r + z*(tally(w, f)+tally(w2, f2)) + v-r
                size = 2*u+2*v-r
                assert (2*yes-size)*(1 if f or f2 or extra else -1) >= r
                count += 1
    return count


if __name__ == "__main__":
    random = Random(382943)
    tests = retries = 0
    for size in (1, 3, 5, 7, 9):
        length = (512*size-1).bit_length()
        for pool in (8*length, 2*length**2, 4*length**2):
            nrows, skipped = selectors(size, pool, random)
            tests += nrows
            retries += skipped
    print("rounded activation laws", tests, "discarded realizations", retries)
    print("literal label maps", residuals(1, 3, (0, 170, 204, 240, 255)))
    print("two-bit label maps", residuals(2, 2, (0, 8, 10, 12, 14, 15)))
    print("private ballot totals", ballot_lists())
