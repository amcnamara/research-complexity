"""Structural checks only. No circuit search, table test, or machine simulation."""

from bisect import bisect_right
from itertools import combinations, product
from math import comb


def powers():
    """Compare distinct binary exponents and supports to the predicted counts."""
    seen = 0
    for d in range(1, 7):
        for t in range(1, d + 1):
            fibers = {}
            for f in product(range(d), repeat=t):
                exponent = [0] * d
                for j, i in enumerate(f):
                    exponent[i] += 1 << j
                assert sum(exponent) == (1 << t) - 1
                assert tuple(exponent) not in fibers
                fibers[tuple(exponent)] = frozenset(f)
            assert len(fibers) == d**t
            supports = set(fibers.values())
            for s in range(1, t + 1):
                assert sum(len(x) == s for x in supports) == comb(d, s)
            seen += len(fibers)
    return seen


def projectors():
    """Apply the forward and reverse transvection differences to individual monomials."""
    def change(word, i, j):
        if word is None or i not in word or j in word:
            return None
        return (word - {i}) | {j}

    checks = 0
    for d in range(2, 8):
        base = frozenset(range(d))
        for s in range(1, d):
            layer = [frozenset(b) for b in combinations(base, s)]
            for target, start in product(layer, repeat=2):
                word = start
                for i, j in product(target, base - target):
                    word = change(change(word, i, j), j, i)
                assert word == (target if start == target else None)
                checks += 1
    return checks


def affine_sets():
    """All affine subsets of a three-dimensional binary space."""
    words = frozenset(range(8))
    events = [frozenset()]
    for size in (1, 2, 4, 8):
        for seq in combinations(words, size):
            A = frozenset(seq)
            if all(x ^ y ^ z in A for x, y, z in product(A, repeat=3)):
                events.append(A)
    assert len(events) == 52
    # Each law is uniform on a punctured space. Every nonzero parity has
    # absolute bias 1/7. All comparisons below multiply expectations by 56.
    checks = 0
    for hole in words:
        D = words - {hole}
        for A, B in product(events, repeat=2):
            assert abs(8 * len(D & A) - 7 * len(A)) <= 8
            E = A | B
            assert 8 * len(D & E) <= 2 * (7 * len(E) + 8)
            if A.isdisjoint(B):
                assert abs(8 * len(D & E) - 7 * len(E)) <= 16
            checks += 1
    return checks


def slabs(p):
    """Intervals of constant floor(log S) and floor(log K), in order."""
    n = 1 << p
    unit = 64 * n**2
    lo, hi = (1 << 21) * n**3, (1 << n) // (64 * n)
    S = lo
    while S <= hi:
        f = S.bit_length() - 1
        r = S // unit
        g = r.bit_length() - 1
        ell = (g * r).bit_length() - 1
        # First possible threshold with K >= 2^(ell+1).
        next_ell = unit * (((1 << (ell + 1)) + g - 1) // g)
        end = min(hi, (1 << (f + 1)) - 1, next_ell - 1)
        assert S <= end
        yield S, end, f, ell
        S = end + 1
    assert S == hi + 1


def window(p):
    n = 1 << p
    N, d = 1 << n, n - p
    M = 1 << d
    counts, term, total = [], 1, 0
    for k in range(d + 1):
        total += term
        counts.append(total)
        term = term * (d-k) // (k+1)
    assert total == M and M * n == N
    intervals = weak = 0
    for start, end, f, ell in slabs(p):
        intervals += 1
        t = min(ell, d//2)
        for S in (start, end):
            r = S // (64*n**2)
            g = r.bit_length() - 1
            K = g * r
            assert S.bit_length() == f + 1 and K.bit_length() == ell + 1
            assert 4096*n*K <= M and p + 19 <= ell < d
            H = (2*f+6)*S+f+2
            assert 128*n*n*K <= H <= 1152*n*n*K
            assert n * counts[ell] > 4*H and n * counts[t] >= 2*H
            assert 0 < (1 << t) - 1 < K
            assert 24 * ((1 << t) - 1) < M
            for b in (1, 1 << (ell-2), 1 << (ell-5)):
                h = (3*H + 2*n*b - 1) // (2*n*b)
                h += (h+1) % 2
                assert h % 2 == 1 and 2*h*n*b >= 3*H > 2*(h-2)*n*b
                assert (2*h*b+1)*n <= 4*H and 4*h < H
        # H is monotone here. Test the sufficient estimate of the rank
        # proof at the upper endpoint. Its conclusion is asymptotic.
        a = (ell+1)//2
        if (16 * H * comb(ell, a)) > (n * (1 << ell) * comb(d, a)):
            weak += 1
            # Fill the smallest degrees first. The previous subspace
            # cannot fill degree k+1, even at this largest H.
            k = bisect_right(counts, 4*H//n) - 1
            assert 0 <= k < k+1 < ell
            assert n*counts[k] <= 4*H < n*counts[k+1]
            tail = sum(comb(ell, s) for s in range(k+2, ell+1))
            assert tail >= 1 << (ell-5)
    return n, intervals, weak


def exception():
    n, d, S = 64, 58, 1 << 52
    H = (2*52+6)*S+52+2
    r = S//(64*n**2)
    K = (r.bit_length()-1) * r
    assert K == 2**39 + 2**35
    B = sum(comb(d, s) for s in range(24))
    assert n*B <= 4*H
    high = sum(comb(39, s) for s in range(24, 40))
    high += sum(comb(35, s) for s in range(23, 36))
    assert 8*high < K
    return K, H, B, high


if __name__ == "__main__":
    print("power terms", powers())
    print("projector cases", projectors())
    print("flat-pair controls", affine_sets())
    print("exception: K, H, B, high powers", *exception())
    print("n, intervals, intervals needing the weighted rank estimate")
    for p in range(6, 13):
        print(*window(p))
