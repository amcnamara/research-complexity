"""Exact finite audit of the pinned construction. Fixed n=11, d=4, graph C4.

No lift search. All evaluations below are integer numerators. The full
ambient price is multiplied by 256 and subsegment heights by 8.
"""

from collections import Counter
from itertools import combinations, product

N, D, K = 11, 4, 8
WORDS = range(1 << N)
S = tuple(9 * j for j in range(K))
CUBE = tuple(x for x in WORDS if x >> 7 == 15)
ZERO = CUBE[:K]
PAIRS = tuple(combinations(range(D), 2))
EDGES = ((0, 1), (1, 2), (2, 3), (3, 0))
PRIMES = tuple(i for i in range(2, 700) if all(i % p for p in range(2, i)))[:N*N+1]
PRIVATE = (11, 13, 17, 19, 23, 29, 31, 37)
ZSTAR = (-1,) + (-1,)*D + (-2,)*len(PAIRS)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def base(x):
    bits = tuple((x >> i) & 1 for i in range(D))
    return (1,) + bits + tuple(bits[i]*bits[j] for i, j in PAIRS)


def tagged():
    # Evaluate the parent linear forms directly on the residue coordinates.
    assert len(PRIMES) == N*N + 1 and set(PRIVATE) <= set(PRIMES)
    used = {p: {x % p for x in S} for p in PRIMES}
    first, projected = [], []
    for x in WORDS:
        missing = sum(x % p not in used[p] for p in PRIMES)
        first.append(-(4 - (x >> 7).bit_count()) * missing)
        singles = [s for s, p in zip(S, PRIVATE)
                   if x % p == s % p and (x >> 10) == 0]
        projected.append(tuple(t - sum(base(s >> 3)[i] for s in singles)
                               for i, t in enumerate(base(x >> 3))))
    assert {x for x in WORDS if first[x] == 0} == set(S + CUBE)
    assert all(projected[s] == (0,)*11 for s in S)
    assert Counter(projected[x] for x in CUBE) == {base(i): K for i in range(16)}
    assert {x for x in CUBE if projected[x] == base(0)} == set(ZERO)
    full = [-256*first[x] - dot(ZSTAR, projected[x]) for x in WORDS]
    assert all(v >= 0 for v in full)
    assert {x for x in WORDS if full[x] == 0} == set(S)
    assert all(full[x] == 1 for x in ZERO)
    return first, projected, full


def generators():
    # Coordinates T_*, T_circle, T_0, ..., T_3 in this order.
    T = [(0,) + tuple(-t for t in base((1 << i) + (1 << j))[1:])
         for i, j in PAIRS]
    G = [tuple(2*x-y for x, y in zip(t, T[0])) for t in T[2:]]
    G += [tuple(a-b-c-e for a, b, c, e in zip(T[0], T[2+i], T[2+j], T[1]))
          for i, j in EDGES]
    assert [dot(ZSTAR, g) for g in G] == [4]*4 + [-8]*4
    return G


# B=2k, s=3, J=8. Q[j][r]/DEN is the slope of interval r at generator j.
T = 3*(2*K + 3*8)
Q = [[(j+1)*(r+1)+1 for r in range(T)] for j in range(8)]
for row in Q:
    row.append(-sum(row))
W = 1 + K*max(-row[-1] for row in Q)
DEN = (T+1)*W


def active(j, r):
    return (j, r, 'upper' if j < 4 else 'lower')


def partition():
    # Hit one generator with every potentially contaminated block.
    danger = list(S + ZERO) + [(j, T, side) for j in range(8)
                               for side in ('lower', 'upper')]
    blocks = [(e, active(0, 2*i), active(0, 2*i+1)) for i, e in enumerate(danger)]
    # Deliberately mix opposite generator types with off-face rows.
    off = iter(x for x in WORDS if x not in S + CUBE)
    probes = []
    for j in range(4):
        probes.append(len(blocks))
        for r in (64, 65):
            blocks.append((active(j, r), active(j+4, r), next(off)))
    rows = list(WORDS) + [(j, r, side) for j in range(8) for r in range(T+1)
                          for side in ('lower', 'upper')]
    seen = {v for b in blocks for v in b}
    rest = [v for v in rows if v not in seen]
    blocks += [tuple(rest[i:i+3]) for i in range(0, len(rest), 3)]
    assert max(map(len, blocks)) == 3
    assert Counter(v for b in blocks for v in b) == Counter(rows)
    return blocks, probes


def weighted(h, shift, bits, multipliers):
    # A vertex-weight preimage supported on a different pair of labels at each end.
    # Scale all weighted slacks by 8*DEN. Full multipliers also use price scale 256.
    paid = [0]*len(WORDS)
    paid[S[shift % K]] = (8-h)*DEN
    paid[ZERO[(shift+3) % K]] = h*DEN
    out = {x: weight * multipliers[x] for x, weight in enumerate(paid)}
    for j, row in enumerate(Q):
        total = 0
        for r, a in enumerate(row):
            width = 8*W + a*h
            assert width > 0
            total += width
            y = bits[j]*width
            out[j, r, 'upper'] = (4 if j < 4 else 0)*(width-y)
            out[j, r, 'lower'] = (8 if j >= 4 else 0)*y
        assert total == 8*DEN
    return out


def read(totals, probes, rise):
    # Each designated two-block minor is evaluated separately, with integer arithmetic.
    f = [0]*8
    for j, i in enumerate(probes):
        a, c = Q[j][64:66]
        b, d = Q[j+4][64:66]
        det = a*d-b*c
        x, y = totals[i:i+2]
        assert det and x >= 0 and y >= 0
        f[j], p = divmod(d*x-b*y, det*rise)
        f[j+4], q = divmod(a*y-c*x, det*rise)
        assert p == q == 0
    assert set(f[:4]) <= {0, 4} and set(f[4:]) <= {0, 8}
    return tuple(int(v == 0) for v in f[:4]) + tuple(v//8 for v in f[4:])


def main():
    first, P, full = tagged()
    heights = {v[0] for v in P}
    assert min(heights) < 0
    for h, row in product(heights, Q):
        assert all(W + a*h > 0 for a in row)
    G = generators()
    blocks, probes = partition()
    patterns, accepted = set(), set()
    clipped = 0
    for idx, u in enumerate(product((1, 3, 5, 7), repeat=4)):
        z = (0,) + (-1,)*4 + tuple(2-4*t for t in (8, 1) + u)
        assert {x for x in S+CUBE if dot(z, P[x]) == 0} == set(S+ZERO)
        assert all(dot(z, P[x]) <= 0 for x in S+CUBE)
        scores = tuple(dot(z, g) for g in G)
        assert all(scores)
        bits = tuple(int(t > 0) for t in scores)
        patterns.add(bits)
        lo, hi = 1 + idx % 3, 4 + idx % 4
        rise = hi-lo
        for face in (False, True):
            # One certificate per sample, fixed across the two endpoints.
            # In the face system only add multiples of the actual equation.
            lam = [a-(idx+1)*u for a, u in zip(full, first)] if face else full
            assert min(lam) >= 0
            lower = weighted(lo, idx, bits, lam)
            upper = weighted(hi, idx+1, bits, lam)
            totals = [sum(upper[i]-lower[i] for i in b) for b in blocks]
            assert sum(totals) == DEN*rise
            positive = [max(t, 0) for t in totals]
            clipped += (totals != positive)
            assert read(totals, probes, rise) == read(positive, probes, rise) == bits
        if sum(bits[4:]) == 4:
            accepted.add(bits[:4])
    assert accepted == {v for v in product((0, 1), repeat=4)
                        if not any(v[i] and v[j] for i, j in EDGES)}
    assert clipped
    print(len(first), "tagged words, height range", (min(heights), max(heights)))
    print(sum(map(len, blocks)), "positive rows,", len(blocks), "blocks")
    print(256, "wall samples,", len(patterns), "patterns,", len(accepted),
          "independent sets,", clipped, "nontrivial clippings")


if __name__ == '__main__':
    main()
