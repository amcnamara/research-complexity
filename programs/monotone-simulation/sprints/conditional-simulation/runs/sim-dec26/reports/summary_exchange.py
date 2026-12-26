"""Checks for preserving an additive summary on the K3 seed. Python 3."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, perm


def arrays():
    # Two distinct evaluation indices from three. The degree bound is two.
    # Averaging over a uniform reserve, its ordered sample is uniform too.
    m, h, d = 7, 2, 3
    labels = range(m)
    counts = Counter()
    orders = list(permutations(labels, (d-1)*h))
    for a, b in product(labels, repeat=2):
        image = [(a + b*x) % m for x in range(1, 4)]
        for i, j in permutations(range(3), h):
            for tail in orders:
                z = (image[i], image[j]) + tail
                if len(set(z)) == len(z):
                    counts[z] += 1
    assert len(counts) == perm(m, h*d)
    assert set(counts.values()) == {perm(3, h)}
    failed = double_only = 0
    for z in counts:
        rows = (z[::2], z[1::2])
        sums = Counter((i+j) % m for i, j in product(*rows))
        start = (z[0]+z[1]) % m
        # Count each singleton state once. No one-position change is silent.
        failed += sums[start] == 1
        assert sum(n == 1 for n in sums.values()) <= m
        if sums[start] > 1:
            other = [(u, v) for u, v in product(*rows)
                     if (u+v) % m == start and (u, v) != z[:2]]
            assert other and all(u != z[0] and v != z[1] for u, v in other)
            double_only += 1
    assert 0 < failed*d**h <= m*len(counts) and double_only
    print("ordered arrays, singleton starts, two changes needed:",
          len(counts), failed, double_only)


def exchanges():
    # Nonconstant affine images over 17. The constant image fails eligibility.
    m, k = 17, 4
    labels = range(m)
    planted = frozenset(range(1, k+1))
    family = {frozenset((a+b*j) % m for j in planted)
              for a in labels for b in range(1, m)}
    assert planted in family

    def wins(x):
        return any(w <= x for w in family)

    usable = collisions = deficit_two = paths = 0
    for rs in combinations(labels, 6):
        pool = frozenset(rs)
        if wins(pool):
            continue
        # A smallest completion suffices. Other winners can use different images.
        available = sorted(planted - pool)
        core = next(frozenset(t) for i in range(1, len(available)+1)
                    for t in combinations(available, i) if wins(pool.union(t)))
        if len(core) < 2:
            continue
        target = next(w for w in sorted(family, key=lambda w: sorted(w))
                      if w <= pool | core)
        assert core <= target and all(not wins(target-{i}) for i in core)
        usable += 1
        for old in combinations(sorted(core), 2):
            for fresh in combinations(sorted(pool-target), 2):
                if (sum(old)-sum(fresh)) % m:
                    continue
                loser = (target.difference(old)).union(fresh)
                assert not wins(loser) and len(loser) == len(target)
                assert sum(loser) % m == sum(target) % m
                deficit = min(len(w-loser) for w in family)
                assert 1 <= deficit <= 2
                collisions += 1
                deficit_two += deficit == 2
                for pos in labels:
                    if pos not in old and pos not in fresh:
                        assert (pos in loser) == (pos in target)
                        paths += 1
    assert usable and collisions and deficit_two and paths
    print("usable pools, exchanges, exactly two missing, untouched bits:",
          usable, collisions, deficit_two, paths)


def sampling():
    # The lower bound concerns ordered samples after a forbidden set is fixed.
    checked = 0
    for r in range(8, 45):
        for blocked in range(1, r//4 + 1):
            for j in range(1, r//2+1):
                assert (comb(r-blocked, j)*r**j
                        >= comb(r, j)*(r-2*blocked)**j)
                checked += 1
    print("reserve avoidance bounds:", checked)


if __name__ == "__main__":
    arrays()
    exchanges()
    sampling()
