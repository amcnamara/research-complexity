"""Finite controls for conversion.md and boundary.md, with integer counts only."""
from collections import Counter
from itertools import combinations_with_replacement, product


def weighted():
    # (9) against sorting with repeated scores, including entire-mass coefficients.
    profiles = 0
    for h in range(4):
        H = 1 << h
        for a, b in combinations_with_replacement(range(H+1), 2):
            weights = a, b-a, H-b
            cuts = {}
            for mask in product((False, True), repeat=3):
                coeffs = [m for m, keep in zip(weights, mask) if keep]
                cuts[mask] = []
                for z in range(H):
                    carry = 0
                    for i in range(h):
                        carry = (carry + (z >> i & 1) + sum(
                            (m >> i & 1) for m in coeffs)) // 2
                    top = carry + sum((m >> h) for m in coeffs)
                    assert top == (sum(coeffs)+z >= H)
                    cuts[mask].append(top)
            for scores in product(range(8), repeat=3):
                expected = sorted(s for s, m in zip(scores, weights) for _ in range(m))
                signals = [cuts[tuple(s >= j for s in scores)] for j in range(1, 8)]
                got = [sum(bits) for bits in zip(*signals)]
                assert got == expected
                profiles += 1
    print("weighted profiles", profiles)


def triple():
    # (10) for H = 16 and all possible aggregate counts.
    H, L = 16, 5
    cases = 0
    for b in range(1, 30):
        for t in range(6*b+2):
            for p in (range(1, L+2) if t%2 else [0]):
                ones = 0
                for u, big, w, count in [(1, 1, 0, L), (0, 1, 0, L),
                                         (0, 0, 0, L+1-p), (0, 0, 1, p)]:
                    cuts = []
                    for j in range(b+1):
                        cuts.append(t >= 6*j+(1 if j == b else 5) or
                                    (t >= 6*j+1 and (big or w)) or
                                    (j > 0 and t >= 6*j-3 and u))
                        if j < b:
                            cuts.append(t >= 6*j+6 or (t >= 6*j+4 and big)
                                        or (t >= 6*j+2 and u))
                    assert cuts == sorted(cuts, reverse=True)
                    ones += (sum(cuts)%2)*count
                if t >= 6*b:
                    ref = H if t%2 else L
                else:
                    ref = (L if t else 0, 2*L+p, L, 2*L+p, L, 2*L+1)[t%6]
                assert ones == ref and 3*(ones if t%2 else H-ones) >= 2*H
                cases += 1
    print("width three times rank cap, cases", cases)


def quantiles(d, b, n):
    P = 1 << (16*d-1).bit_length()
    assert 16*d <= P < 32*d
    M = P*P*4**(n+1)
    H = P*M
    e = H*(d-b)//(2*d)
    ranks, counts = [], []
    for j in range(d+1):
        grid = (2*j*b+d-b)*P % (2*d) == 0
        rank = (j*b*H+(d-1 if grid else 0))//d
        c = rank+e
        if grid:
            assert c % M == 0
        else:
            assert M <= 4*d*(c % M) <= M*(4*d-1)
        ranks.append(rank)
        counts.append(c)
    return P, M, H, e, ranks, counts


def boundary():
    deficits = Counter()
    edges = prefixes = 0
    for d in range(2, 120):
        for b in range(1, d):
            P, M, H, e, r, c = quantiles(d, b, 0)
            assert (r[0], r[d]) == (0, b*H)
            for j in range(1, d+1):
                missing = H-e-(c[j]-r[j-1])
                deficits[missing] += 1
                assert 0 <= missing <= 3
                if c[j] % M == 0:
                    assert missing == 0
                    edges += 1
            if d > 20:
                continue
            for l in range(P):
                # Compare extremes, so within-group choices can be arbitrary.
                lo, hi = l*M, (l+1)*M-1
                for j in range(d+1):
                    assert (r[j]+hi)//H <= (c[j]+lo)//H
                    if j:
                        assert (c[j]+hi)//H <= (r[j-1]+lo)//H + 1
                        assert (r[j-1]+hi)//H <= (r[j]+lo)//H
                        assert (c[j-1]+hi)//H <= (c[j]+lo)//H
                    else:
                        assert (c[0]+hi)//H <= 1
                assert (c[d]+hi)//H <= b+1
                prefixes += 1
    print("ranks, grid edges, missing votes, prefixes", sum(deficits.values()),
          edges, sorted(deficits.items()), prefixes)


def four_votes():
    # One data bit, one pair and two spares. Deduplicate identical events.
    cases = set()
    for d in range(2, 5):
        for b in range(1, d):
            P, M, H, e, r, c = quantiles(d, b, 1)
            for j in range(d+1):
                if c[j] % M:
                    cases.add((P, c[j] % M))
    edges = 0
    for P, K in sorted(cases):
        N = 16
        M = P*P*N
        A = (P-1)*N + N-4*3
        allowed = [z for z in range(M) if z//(P*N) and z//N%P < P-1]
        assert A <= K <= A+len(allowed)
        threshold = allowed[A-K] if K > A else M
        for mode in ("zero", "id", "one"):
            values = bytearray()
            for x in (0, 1):
                f = {"zero": 0, "id": x, "one": 1}[mode]
                for z in range(M):
                    a, t = z//(P*N), z//N%P
                    lo, hi = z & 1, z >> 1 & 1
                    J = lo and hi
                    out = {"zero": 0, "id": hi, "one": 1}[mode]
                    W = (lo or hi) and out and (lo or x)
                    values.append((t == P-1 and (a > 0 or J))
                                  or (a > 0 and z >= threshold)
                                  or (t == P-1 and W))
                successes = sum(values[-M:])
                assert (successes >= K+4) if f else (successes == K)
            # Verify increasingness along every edge in the data and coin cube.
            for j in range(M.bit_length()):
                bit = 1 << j
                for z in range(2*M):
                    if not z & bit:
                        assert values[z] <= values[z+bit]
                        edges += 1
    print("distinct four-vote calibrations and tested edges", len(cases), edges)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all assertions are checked.")
    weighted()
    triple()
    boundary()
    four_votes()
