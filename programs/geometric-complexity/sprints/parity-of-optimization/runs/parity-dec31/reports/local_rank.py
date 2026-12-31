"""Finite checks of the quadratic bound and the internal wall control only."""
from collections import Counter
from itertools import combinations, product


def label(x, n):
    out = x
    for k, (i, j) in enumerate(combinations(range(n), 2), n):
        if x >> i & x >> j & 1:
            out |= 1 << k
    return out


def rank(rows):
    pivots = {}
    for z in rows:
        while z:
            t = z.bit_length()
            if t not in pivots:
                pivots[t] = z
                break
            z ^= pivots[t]
    return len(pivots)


def small_images():
    # All linear projections of the six-bit label into three bits.
    found = Counter()
    cols = [[j for j in range(6) if label(x, 3) >> j & 1] for x in range(8)]
    for a in product(range(8), repeat=6):
        vals = set()
        for c in cols:
            v = 0
            for i in c:
                v ^= a[i]
            vals.add(v)
        h = (len(vals)-1).bit_length()
        r = rank(vals)
        assert r == rank(a) and r <= 2*h*(h+2)
        found[len(vals), r] += 1
    assert sum(found.values()) == 8**6
    print("three-bit image size and rank", sorted(found.items()))


def cycle(n):
    D = n*(n+1)//2
    words = {0} | {1 << i for i in range(n)}
    for i, j in combinations(range(n), 2):
        k = next(t for t in range(n) if t not in (i, j))
        pair = (1 << i) | (1 << j)
        words.update((pair, pair | (1 << k)))
    A = sorted(words)
    p = {x: label(x, n) for x in range(1 << n)}
    E = list(zip(A, A[1:] + A[:1]))
    assert len(A) <= 1 + n*n
    assert len({p[y] ^ p[z] for y, z in E}) == len(E)
    # For each tested triple, two coordinates distinguish all three labels.
    # The written interpolation proof then exposes the triangle.
    for x in p:
        rows = []
        for y, z in E:
            if x in (y, z):
                continue
            assert any(len({x & m, y & m, z & m}) == 3 for m in
                       ((1 << i) | (1 << j) for i, j in combinations(range(n), 2)))
            rows.append(p[y] ^ p[z])
        assert rank(rows) == D
    print(n, "bits,", len(A), "edges, rank", D, "at all", len(p), "words")


if __name__ == "__main__":
    tiny = [label(x, 2) for x in range(4)]
    assert rank(tiny) == 3 and rank([v ^ tiny[1] for v in tiny[1:]]) == 2
    small_images()
    for bits in range(3, 10):
        cycle(bits)
