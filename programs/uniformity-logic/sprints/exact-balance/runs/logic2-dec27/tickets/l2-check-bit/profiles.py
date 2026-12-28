"""Count finite populations of public windows with synthetic labels only."""

from collections import Counter
from functools import cache
from itertools import product


@cache
def distribution(M, marks):
    # For each two-bit suffix keep a polynomial in the number of hits.
    # Radix exceeds even the total population of all M+2 relevant bits.
    bits = M+3
    poly = [1]*4
    for _ in range(M):
        out = [0]*4
        for u, coeffs in enumerate(poly):
            for v in (0, 1):
                block = 2*u+v
                out[block % 4] += coeffs << (bits*int(block in marks))
        poly = out
    packed = sum(poly)
    result = tuple((packed >> (bits*i)) % (1 << bits) for i in range(M+1))
    assert sum(result) == 1 << (M+2)
    return result


def check(hist, q, U, A, N, stats):
    M = 2*q*q
    assert sum(hist) == N
    assert sum(h*k for h, k in enumerate(hist))*U == M*A*N
    assert sum((h*U-M*A)**2*k for h, k in enumerate(hist)) == N*M*A*(U-A)
    passed = [sum(hist[2*i*q:]) for i in range(1, q)]
    for i, x in enumerate(passed, 1):
        for z in passed[i:]:
            # Failure at the lower threshold versus success at the higher.
            assert 4*min(N-x, z) <= N
            stats["pairs"] += 1
        if A*q <= (i-1)*U:
            assert 8*x <= N
        if A*q >= (i+1)*U:
            assert 8*x >= 7*N
    free = [i for i, x in enumerate(passed, 1) if N < 3*x < 2*N]
    assert len(free) <= 1
    stats["one free"] += len(free)
    for bit in range(1+len(free)):
        yes = [i for i, x in enumerate(passed, 1)
               if 3*x >= 2*N or (i in free and bit)]
        last = max(yes, default=0)
        assert yes == list(range(1, last+1))
        assert -U <= q*A-last*U <= 2*U
        stats["replies"] += 1
    stats["populations"] += 1


def clustered(q, stats):
    # All predicates on three consecutive bits. Use a length leaving
    # only one slack bit in the full seed. Sum over all first mask triples.
    M = 2*q*q
    r = M//2-2
    L = 4*(r+1)
    assert L == 2*r+M
    for mask in range(256):
        marks = [u for u in range(8) if mask & (1 << u)]
        terms = [distribution(M, frozenset(x ^ u for u in marks))
                 for x in range(8)]
        hist = [sum(col) << (L-3-(M+2)) for col in zip(*terms)]
        check(hist, q, 8, len(marks), 1 << L, stats)


def whole_words(stats):
    # Enumerate used bits, weighting by the unused positions. Compare a rare
    # and a clustered event on four-bit words. Repeated labels have no weight.
    r, q = 4, 2
    L, M, U = 4*(r+1), 2*q*q, 1 << r
    labels = [[], [0, 0], [15], list(range(3, 12)), list(range(U))]
    hist = [[0]*(M+1) for _ in labels]
    masks = [set(row) for row in labels]
    collapsed = 0
    for y, x in product(range(1 << (r+M-1)), range(U)):
        w = [x ^ ((y >> j) % U) for j in range(M)]
        for outcomes, bins in zip(masks, hist):
            hits = sum(z in outcomes for z in w)
            bins[hits] += 1 << (L-2*r-M+1)
        collapsed += len(set(w)) < 2*q
    for bins, outcomes in zip(hist, masks):
        check(bins, q, U, len(outcomes), 1 << L, stats)
    assert collapsed > 0
    print("Effective seeds losing an all-positive threshold after deduplication",
          collapsed)


def synthetic():
    # The weaker pointwise implications alone admit a reply reversal.
    # With q=8 and p=7/16, indices 3 and 4 are both unconstrained.
    q, U, A = 8, 16, 7
    replies = [1, 1, 0, 1, 0, 0, 0]
    for i, b in enumerate(replies, 1):
        if q*A <= (i-1)*U:
            assert b == 0
        if q*A >= (i+1)*U:
            assert b == 1
    assert abs(4*U-q*A) <= 2*U


if __name__ == "__main__":
    stats = Counter()
    synthetic()
    whole_words(stats)
    for q in (4, 8):
        clustered(q, stats)
    print(dict(stats))
