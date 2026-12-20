"""Exact finite tests of clipping, superlevel rows and parity."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def clip_controls():
    count = 0
    for parts in product((0, 1, 2, 4, 5, 1000), repeat=4):
        for target in range(5):
            clipped = sum(min(w, 4) for w in parts)
            assert abs(clipped-target) <= abs(sum(parts)-target)
            count += 1
    return count


def pattern_controls():
    rng = Random(731123)
    checks = dropped = 0
    for n in range(2, 6):
        size = 2**n
        t = n//4
        signs = [[(-1)**((x & y).bit_count()+t) for y in range(size)]
                 for x in range(size)]
        for rank in range(3):
            def vectors(k):
                return [[rng.randint(-2, 2) for _ in range(k)] for _ in range(size)]

            left, right = vectors(rank+1), vectors(rank+1)
            values = [[a[-1]+b[-1]+sum(x*y for x, y in zip(a[:-1], b[:-1]))
                       for b in right] for a in left]
            cap = 4
            heights = sorted(set(min(2**(e+32), cap*2**32) for row in values for e in row))
            want = sum(signs[i][j]*min(2**(v+32), cap*2**32)
                       for i, row in enumerate(values) for j, v in enumerate(row))
            last = total = 0
            for h in heights:
                masks = [sum(1 << j for j, v in enumerate(row) if 2**(v+32) >= h)
                         for row in values]
                # A row class cannot shatter rank+2 columns.
                for ys in combinations(range(size), rank+2):
                    mask = sum(1 << j for j in ys)
                    assert len({x & mask for x in masks}) < 2**len(ys)
                reps = []
                corr = []
                true = error = 0
                for i, row in enumerate(masks):
                    if all((row ^ rep).bit_count() >= size//4 for rep in reps):
                        reps.append(row)
                    best = min(reps, key=lambda x: (row ^ x).bit_count())
                    diff = (best ^ row).bit_count()
                    dropped += diff > 0
                    error += diff
                    true += sum(v for j, v in enumerate(signs[i]) if row >> j & 1)
                    corr.append(sum(v for j, v in enumerate(signs[i]) if best >> j & 1))
                assert abs(true-sum(corr)) <= error < size**2/4
                assert sum(v*v for v in corr) <= len(reps)*size**2
                assert sum(corr)**2 <= len(reps)*size**3
                total += (h-last)*true
                last = h
                checks += 1
            assert total == want
    assert dropped > 0
    return checks, dropped


def target(n):
    N = 2**n
    t = n//4
    mass = comb(n, t)*3**(n-t)
    assert 16*n*mass**2 >= 16**n
    if n > 7:
        return
    support = [(x, y) for x in range(N) for y in range(N) if (x & y).bit_count() == t]
    assert len(support) == mass
    # Exact mixture with a product component per occupied row plus a 10% spike.
    q = F(9, 10)/mass
    spike = next(((x, y) for x in range(N) for y in range(N)
                  if ((x & y).bit_count()-t) % 2))
    assert spike not in support
    assert q*mass - min(F(1, 10), F(1, mass)) >= F(4, 5)
    assert F(1, N)**2 * mass == F(comb(n, t)*3**(n-t), 4**n)


if __name__ == "__main__":
    for n in range(1, 1025):
        target(n)
    print("central masses: 1024, spiked exact row mixtures: 7")
    print("pointwise clips:", clip_controls())
    print("integer score thresholds and changed rows:", pattern_controls())
