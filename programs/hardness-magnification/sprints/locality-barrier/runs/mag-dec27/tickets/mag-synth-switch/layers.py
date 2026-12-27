"""Finite checks of the advice and packed identification comparison."""
from collections import Counter
from itertools import combinations, product
from math import comb


def layer_check(blocks, b, t, stats):
    # Every location set has some occupancy profile. On the exact layer
    # the number of words including it depends only on this profile.
    total = comb(b, t)**blocks
    for profile in product(range(b+1), repeat=blocks):
        r = sum(profile)
        containing = 1
        for k in profile:
            containing *= comb(b-k, t-k) if k <= t else 0
        assert b**r * containing <= t**r * total
        stats["profiles"] += 1


def menu_check(blocks, b, t, stats):
    patterns = tuple(s for j in range(t+1) for s in combinations(range(b), j))
    rank = {s: i for i, s in enumerate(patterns)}
    w = (len(rank)-1).bit_length()
    n, cap = blocks*b, blocks*t
    layer = comb(b, t)**blocks
    for raw in range(blocks+1):
        for d in range(cap if raw == blocks else blocks*w, n+1):
            group = d // cap
            m = (raw*b + group-1)//group
            q = (blocks-raw)*w
            msize = comb(m, raw*t)
            assert raw*t*group + q <= d
            assert raw*t <= m
            # Use the actual number of index choices, including unused ones.
            for r in range(1, cap+1):
                unseen = b**r - msize * comb(d, r) * t**r
                small = sum(comb(d, j) for j in range(r))
                assert unseen * layer <= b**r * msize * (1 << q) * small
                stats["effective"] += unseen > 0
                stats["inequalities"] += 1
            # Decode every product word. Sort the selected groups, pad
            # with the first unused groups and read every chosen position.
            for word in product(patterns, repeat=blocks):
                ones = {j*b + i for j in range(raw) for i in word[j]}
                labels = {i // group for i in ones}
                labels.update(sorted(set(range(m)) - labels)[:raw*t - len(labels)])
                assert len(labels) == raw*t
                taps = [i for j in sorted(labels)
                        for i in range(j*group, min((j+1)*group, raw*b))]
                bits = [i in ones for i in taps]
                codes = [rank[s] for s in word[raw:]]
                assert len(taps) + w*len(codes) <= d
                assert all(code < 1 << w for code in codes)
                got = {i for i, bit in zip(taps, bits) if bit}
                assert got == ones
                assert tuple(patterns[code] for code in codes) == word[raw:]
                stats["decoded"] += 1
            stats["menus"] += 1


if __name__ == "__main__":
    counts = Counter()
    for L in (1, 2, 3):
        for B in range(2, 7):
            for weight in range(1, min(2, B//2)+1):
                layer_check(L, B, weight, counts)
                menu_check(L, B, weight, counts)
    print(dict(sorted(counts.items())))
