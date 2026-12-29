"""Small tests for the fixed measurement, the sole gain and mask bounds."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(4381)
stats = Counter()


def closure(n, pairs):
    reach = [{i} for i in range(n)]
    for i, j in pairs:
        reach[i].add(j)
        reach[j].add(i)
    for j in range(n):
        for i in range(n):
            if j in reach[i]:
                reach[i].update(reach[j])
    return reach


def components():
    # Arbitrary exterior edge, root and branching choices. Two fresh
    # connected sets. Only a unit site can announce its set.
    for edges, roots, multi in product(range(4), range(8), range(256)):
        edgeset = [(0, 1), (1, 2), (3, 4)]
        edgeset += [(5+j, 6+j) for j in range(2) if edges >> j & 1]
        r = closure(8, edgeset)
        tagged = {0, 4} | {5+j for j in range(3) if roots >> j & 1}
        active = {i for i in tagged if any(multi >> j & 1 for j in r[i])}
        charged = {i for i in range(8) if r[i] & active}
        for piece, root in [({0, 1, 2}, 0), ({3, 4}, 4)]:
            amb = any(multi >> j & 1 for j in piece)
            assert active & piece == ({root} if amb else set())
            assert charged & piece == (piece if amb else set())
            stats["components"] += 1


def signals():
    # Compute every live triple under positive comparisons in a small box.
    for U in range(2, 8):
        for F in product(range(6), repeat=3):
            for err in range(U):
                R = 17*U+err
                guard = []
                for y in F:
                    guard.append([x for x in range(6)
                                  if R+y >= 17*U+x and R-y >= 17*U-x])
                assert all(f in live for f, live in zip(F, guard))
                assert all(abs(x-y) < U for y, live in zip(F, guard) for x in live)
                stats["threshold boxes"] += 1
    for x in range(256):
        for j in range(3):
            t = (x >> j) & 1
            u = ((x+1) >> j) & 1
            assert x+t <= x+1+u and x-t <= x+1-u
            stats["positive updates"] += 1


def earlier_gain():
    # End phases have constant designated bit and cannot supply both endpoints.
    # Low/middle/high are 0,1,2. Increasing order.
    for a, b in combinations([0, 1, 2], 2):
        if (a, b) == (0, 2):
            continue
        for l, r in product([0, 1], repeat=2):
            x = 0 if a == 1 or l else 1
            y = 2 if b == 1 or r else 1
            codes = [(0, 0), (0, 1), (1, 1)]
            assert any(p < q for p, q in zip(codes[x], codes[y]))
            stats["crossings"] += 1
    # Missing target pair across the active phase for every two-bit vector.
    for a, b in product(range(64), repeat=2):
        for i in range(3):
            if not a >> i & 1 and b >> i & 1:
                x = tuple((a >> i) & 1 for _ in range(2))
                y = tuple((b >> i) & 1 for _ in range(2))
                assert any(p < q for p, q in zip(x, y))
                stats["middle gains"] += 1


def masks():
    for w in range(1, 16):
        N = 113
        for R, H in product(range(N+1), range(64)):
            q = R//w
            s = H.bit_count()
            mask = R+s+N-q*w+(6-s)
            assert N+6 <= mask < N+6+w
            stats["masks"] += 1
            if s and R % w == w-1:
                assert mask+1 == N+6+w
                stats["clamp high"] += 1
            if s < 6:
                assert R+s < N+6
                stats["clamp low"] += 1
    for _ in range(5000):
        g = rng.randrange(1, 64)
        P = rng.randrange(1, 1000000)
        k = (P//g).bit_length()
        if k >= 6:
            assert (P+2*(P//16))//(96*g) < 1 << (k-6)
            stats["room"] += 1


if __name__ == "__main__":
    components()
    signals()
    earlier_gain()
    masks()
    print(dict(stats))
