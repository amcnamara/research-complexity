"""Direct checks on spanning prefixes for the last two exposure steps."""
from fractions import Fraction as F
from math import prod
from omit import rank


def check(rows, k, r):
    assert rank(rows) == k and len(rows)+r >= k+6 and r in (1, 2)
    n = len(rows)+r
    coloops = tuple(j for j in range(len(rows)) if rank(rows[:j]+rows[j+1:]) < k)
    assert all(rows[j] == 1 << j for j in coloops)
    bits = sum(1 << j for j in coloops)
    width = 1 << k
    scores = [[[0]*width for _ in range(7)] for _ in range(2)]
    for mask in range(1 << n):
        d = mask.bit_count()
        if d > 6:
            continue
        kept = tuple(v for j, v in enumerate(rows) if not mask >> j & 1)
        split = (mask & bits).bit_count() >= r
        old = rank(kept)
        use = not (mask >> len(rows) & 1)
        tail = r == 2 and not (mask >> (n-1) & 1)
        for y in range(width):
            a = rank(kept+(y,)) if use and old < k else old
            # Probabilities scaled by two. One fresh tail row can finish
            # precisely a hyperplane, with probability one half.
            scores[split][d][y] += 2*(a == k) + int(tail and a == k-1)
    reduced, extras = scores
    full = [[x+y for x, y in zip(f, g, strict=True)] for f, g in zip(*scores, strict=True)]
    for f in full:
        for j in coloops:
            assert all(f[y] <= f[y | (1 << j)] for y in range(width))
    for f in extras:
        assert len({sum(f[y ^ u] for u in range(width) if not u & ~bits)
                    for y in range(width) if not y & bits}) == 1
    for v in range(1, width):
        if v & bits:
            continue
        prev = F(0)
        for f in reduced:
            mag = F(-sum(x*(-1)**((y & v).bit_count()) for y, x in enumerate(f)), sum(f))
            assert mag >= prev
            prev = mag
    for ds in ((6, 5, 4, 3, 2, 1), (6, 6, 5, 5, 4, 3, 2)):
        lhs = sum(prod(full[d][y] for d in ds) for y in range(width))
        assert lhs * width**(len(ds)-1) >= prod(sum(full[d]) for d in ds)
    print('exposure', n, k, r, 'coloops', len(coloops), 'frequencies', (width >> len(coloops))-1)


if __name__ == '__main__':
    # The rank-six prefix whose code gives the negative eleven-position union.
    words = (3, 134, 266, 530, 1056, 1088)
    rows = tuple(sum(((v >> i) & 1) << j for j, v in enumerate(words)) for i in range(11))
    check(rows, 6, 1)
    check(rows, 6, 2)
    for r in (1, 2):
        check((1, 2, 4, 8, 16, 12, 24, 28, 20, 0), 5, r)
        check((1, 2, 4, 8, 16, 24, 8, 24, 16, 0), 5, r)
