"""Finite checks for the sixth review. All boards below are synthetic fixtures."""
from itertools import product
from collections import Counter


def chains():
    """Compare all truth tables on up to three independent queries."""
    cases = 0
    for k in range(4):
        for table in product((0, 1), repeat=1 << k):
            length = [0] * len(table)
            for end in range(1 << k):
                length[end] = max((length[p] + (table[p] != table[end])
                                   for p in range(end) if p & end == p), default=0)
                possible = [length[i] for i in range(end+1) if i & end == i]
                assert table[end] == (table[0] ^ (max(possible) % 2))
                cases += 1
    return cases


def levels():
    """Vary the actual subdivision, not just the totals of the two votes."""
    cases = skips = 0
    for u in range(1, 5):
        for counts in product(range(13), repeat=u):
            M = 1 << (u-1).bit_length()
            T = sum(counts)
            if T % 2 == 0:
                continue
            for tags in product((0, 1), repeat=u):
                ones = sum(a*b for a, b in zip(counts, tags))
                e = min(ones, T-ones)
                for q in (2, 4, 8):
                    if 2 * M * q * e > T:
                        continue
                    for start in {t for t, a in zip(tags, counts) if a}:
                        flags = []
                        j = 0
                        while q**j <= T:
                            flags.append(any(t == (start ^ (j % 2)) and a >= q**j
                                             for t, a in zip(tags, counts)))
                            j += 1
                        last = max(i for i, h in enumerate(flags) if h)
                        assert bool(start ^ (last % 2)) == (2*ones > T)
                        skips += int(not all(flags[:last]))
                        cases += 1
    return cases, skips


def masks():
    """Brute-force the carry-class multiplicity on non-power-of-two intervals."""
    cases = 0
    for w in range(1, 7):
        for mask in range(1 << w):
            for lo, hi in [(0, (1 << w)-1), (1, (1 << w)-2),
                           ((1 << w)//3, (2 << w)//3)]:
                actual = Counter()
                for v in range(lo, hi):
                    carry = ((v+1) & -(v+1)).bit_length()-1
                    actual[carry, v & mask, (v+1) & mask] += 1
                for (c, a, b), total in actual.items():
                    low = (2 << c)-1
                    assert b == (a ^ (mask & low))
                    fixed = mask | low
                    val = a | ((1 << c)-1)

                    def before(limit):
                        n = 0
                        for j in reversed(range(w)):
                            bit = 1 << j
                            if limit & bit and not val & bit:
                                n += 1 << (j - (fixed & (bit-1)).bit_count())
                            if fixed & bit and (limit ^ val) & bit:
                                break
                        return n

                    assert before(hi)-before(lo) == total
                    cases += 1
    return cases


def vote(a, b, c, side):
    if len({a, b, c}) < 3:
        return None
    sign = 1 if (b-a) % 3 == 1 else -1
    return (side, sign, side ^ int(sign < 0))


def band_board(start, selections, n, L):
    """Check the stripe edges by oriented triangles, including the continuous bottom."""
    k = len(selections)
    h = k*L + 2
    H = 1 << h
    B = (2*k+1).bit_length()
    unit = H << B
    W = 72*unit
    S = W//2
    a, z = 64*unit, 80*unit
    # Cover all cells by intervals of identical horizontal behaviour.
    cuts = sorted({0, 1, a-1, a, W-2, W-1, W, W+1, z-1, z, 2*W-1, 2*W})
    hits = Counter()
    supplied = []
    for y in range((2*k+1)*H+1):
        def lab(x, y):
            if y == 0:
                return {W-1: 0, W: 1}.get(x, 2)
            if not a <= x < z:
                return 2
            band = y >> h
            if band == 0:
                return 0 if start else 2
            i = band//2
            if not (1 <= i <= k and band == 2*i):
                return 2
            word = (y >> (h-n)) & ((1 << n)-1)
            if not (selections[i-1] >> word) & 1:
                return 2
            phase = (y >> (h-i*L-2)) & 3
            if phase >= 2:
                return 2
            return start ^ (i % 2) ^ phase

        for x, end in zip(cuts, cuts[1:]):
            u, v, w, r = lab(x, y), lab(x+1, y), lab(x+1, y+1), lab(x, y+1)
            for t, tri in enumerate(((u, v, w), (u, w, r))):
                rec = vote(*tri, int(x >= W))
                if rec is None:
                    continue
                assert end == x+1 and x//S in (1, 2) and y//S == 0
                hits[rec] += 1
                if y == 0:
                    supplied.append((x, t, rec))
    assert supplied == [(W-1+start, 0, (start, 1, start))]
    expected = Counter({(start, 1, start): 1})
    result = start
    for i, mask in enumerate(selections, 1):
        if mask:
            result = start ^ (i % 2)
            copies = mask.bit_count() << (i*L-n)
            expected[0, 1-2*result, result] += copies
            expected[1, 2*result-1, result] += copies
    assert expected == hits
    T = sum(hits.values())
    right = sum(cnt*sign for (side, sign, _), cnt in hits.items() if side)
    assert (right > 0) == result
    assert right not in (0, 1) or T == 1
    errors = sum(cnt for (_, _, tag), cnt in hits.items() if tag != result)
    assert 2 * errors * (1 << (L-n-2)) <= T
    assert T-2*errors == abs(2*right-1)
    return T


def sizes():
    """At reciprocal exponents, compare the actual header and gate charges."""
    cases = 0
    for k in range(1, 10):
        for n in (1, 4, 32, 64):
            for f in (n, 2*n+6, n*n+20):
                # Generous per-band allowance incl. a padded verifier of f gates.
                B = (2*k+1).bit_length()
                g = k*(f+B+32) + 2*B+50
                for L in (1 << 30, 1 << 40):
                    q = k*L+2+B
                    i = 2*q+15
                    w = (i+g+1).bit_length()
                    N = 2*(q+6+2+1)+3 + i+g+2 + g*(4+2*w)+2*w + i+1
                    assert 6*k*L < N
                    # Level k at lambda = 1/(6(k+1)).
                    assert N <= 6*(k+1)*(L-n-2)
                    # Level k with floor(N^(3/4)) slack at 1/(6k).
                    assert (N-6*k*(L-n-2))**4 <= N**3
                    cases += 1
    return cases


if __name__ == "__main__":
    print("Truth table inputs", chains())
    print("Class histograms, including skipped levels", levels())
    print("Carry classes", masks())
    boards = faces = 0
    for k, n, L in [(1, 2, 5), (2, 1, 4), (3, 0, 3)]:
        for start in (0, 1):
            for choices in product(range(1 << (1 << n)), repeat=k):
                faces += band_board(start, choices, n, L)
                boards += 1
    print("Stripe boards and faces", boards, faces)
    print("Length checks", sizes())
