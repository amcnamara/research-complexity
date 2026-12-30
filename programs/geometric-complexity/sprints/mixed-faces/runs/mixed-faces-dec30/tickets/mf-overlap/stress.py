"""Exact tests of axis restrictions on first-layer data. No product computation."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import ceil, log
from random import Random


def folded(u, n):
    steps = (n*n-1).bit_length()
    x = Q(u, 2**steps)
    for _ in range(steps+1):
        x = 2*x-4*max(x-Q(1, 2), 0)
    return x


def ties():
    tested = 0
    for n in (4, 9, 16):
        for m in range(11*(n*n-1)+1):
            start = Q(m, 11)
            for target in (0, 1):
                u = ceil(start-Q(target, 2))+Q(target, 2)
                assert start <= u <= start+1
                assert folded(u, n) == target
                tested += 1
    print("exact tent extrema:", tested)


def sparse():
    h = 5
    points = list(product(range(h), repeat=2))
    groups = [{(u, (a*u+b) % h) for u in range(h)}
              for a, b in points]
    groups.extend({(b, u) for u in range(h)} for b in range(h))
    masks = [sum(1 << i for i, g in enumerate(groups) if p in g)
             for p in points]
    axes = [((1 << p[0]) | (1 << (h+p[1]))) for p in points]
    checked = 0
    for k in range(1, h+1):
        for selected in combinations(range(h*h), k):
            tilted = flat = 0
            for j in selected:
                tilted |= masks[j]
                flat |= axes[j]
            assert flat.bit_count()**2 >= 4*k
            assert tilted.bit_count() >= k*(h+1)-k*(k-1)//2
            checked += 1
    print("subsets for both sparse examples:", checked)


def dense():
    # With n=256, 32 image rows plus 3 extra rows are already large.
    rng = Random(9230)
    n = 256
    count = ceil(16*n*log(n))
    copies = ceil(2*n*n/count)
    groups = set()
    smallest = n
    missed = 0
    for bank in (0, 1):
        left = range(bank*(n//2), (bank+1)*(n//2))
        opposite = range((1-bank)*(n//2), (2-bank)*(n//2))
        triples = combinations(opposite, 3)
        # Accumulate hit sets as bit vectors. Each map has n-1 active axes.
        hits = [[0]*n for _ in left]
        for i in range(count):
            image = set()
            bit = 1 << i
            for a in range(1, n):
                j = rng.randrange(n//2)
                hits[j][a] |= bit
                image.add(left[j])
            assert len(image) >= n//8
            core = sum(1 << j for j in image)
            for _ in range(copies):
                rows = core | sum(1 << j for j in next(triples))
                assert rows not in groups
                groups.add(rows)
                smallest = min(smallest, rows.bit_count())
        # Test fixed strips, least-hit pairs, and random lists.
        pool = list(product(range(n//2), range(1, n)))
        lists = [pool[:2*n], sorted(pool, key=lambda p: p[1])[:2*n],
                 sorted(pool, key=lambda p: hits[p[0]][p[1]].bit_count())[:2*n]]
        for _ in range(100):
            lists.append(rng.sample(pool, 2*n))
        for pairs in lists:
            mask = 0
            for j, a in pairs:
                mask |= hits[j][a]
            assert 2*mask.bit_count() >= count
            assert copies*mask.bit_count() >= n*n
            missed = max(missed, count-mask.bit_count())
    print("maps/bank, copies, groups, smallest size, max sampled misses:",
          count, copies, len(groups), smallest, missed)


if __name__ == "__main__":
    ties()
    sparse()
    dense()
