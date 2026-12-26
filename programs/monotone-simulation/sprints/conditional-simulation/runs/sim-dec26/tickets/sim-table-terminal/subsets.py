"""Conditioning, available pairs and arbitrary-weight tests."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, exp
from random import Random

counts = Counter()
rng = Random(1234)


def occupancy(m, total, half, h):
    # Independent slots conditioned on exact size, counted by convolution.
    a = Counter({(0, 0): 1})
    for _ in range(h):
        b = Counter()
        for (j, k), mult in a.items():
            for p, q in product(range(half+1), repeat=2):
                if j+p+q <= m:
                    b[j+p+q, k+(p*q > 0)] += mult * comb(half, p) * comb(half, q)
        a = b
    ans = Counter()
    for (j, k), mult in a.items():
        ans[k] += mult * comb(total-2*half*h, m-j)
    return +ans


for total in range(2, 15):
    for m in range(1, total+1):
        for half in range(1, total//2+1):
            h = total//(2*half)
            hist = Counter()
            for f in combinations(range(total), m):
                slot = {x//half for x in f}
                count = sum(2*i in slot and 2*i+1 in slot for i in range(h))
                hist[count] += 1
            assert hist == occupancy(m, total, half, h)
            counts["placements"] += sum(hist.values())

for m in (128, 256, 512, 1024, 2048):
    # In the scale m=M choose pairs. Every group is usable.
    assert m//2 > m//16
    for h in (m//8, m//4, m//2):
        assert sum(comb(h, j) for j in range((h+3)//4)) / (2**h) <= exp(-h/16)
        counts["tails"] += 1

for d, h in ((1, 5), (2, 4), (3, 3), (4, 2)):
    group = list(combinations(range(2*d), d))
    opposite = sum((0 in v) != (1 in v) for v in group)
    assert opposite*(2*d-1) == len(group)*d
    hist = defaultdict(Counter)
    for word in product(group, repeat=h):
        seen = tuple(tuple(i for i in v if i > 1) for v in word)
        choice = tuple(0 in v for v in word if (0 in v) != (1 in v))
        hist[seen][choice] += 1
    for choices in hist.values():
        assert len(choices) == 2**len(next(iter(choices)))
        assert set(choices.values()) == {1}
        counts["conditional"] += 1


def weighted(r, g, k):
    labels = set(range(2*r))
    weights = [[rng.choice([0, 1, 1, 3, 4, 13, 1 << 150]) for _ in labels]
               for _ in range(k)]
    records = {}
    for choice in product((0, 1), repeat=r):
        high = {2*i + v for i, v in enumerate(choice)}
        for mask in combinations(labels-high, r-g-2):
            avail = labels.difference(mask)
            low = avail-high
            record = []
            covered = set()
            for w in weights:
                order = sorted(avail, key=lambda x: (-w[x], x))
                first, second = [i for i in order if i in low][:2]
                length = order.index(second)
                record.append((length, first))
                covered.update(set(order[:length]) - {first})
            assert covered <= high
            if covered == high:
                key = mask, tuple(record)
                assert key not in records
                records[key] = high
                counts["covered"] += 1
                continue
            for e in high-covered:
                others = low - {e ^ 1}
                add = {max(others, key=w.__getitem__) for w in weights}
                assert len(add) <= g+1 <= len(others)
                add.update(sorted(others-add)[:g+1-len(add)])
                y = high.difference({e}) | add
                assert len(y) == r+g and not y.intersection(mask)
                assert not y.intersection({e, e ^ 1})
                for w in weights:
                    assert sum(w[i] for i in y) >= sum(w[i] for i in high)
                counts["domination"] += 1


for size in range(3, 8):
    for gap in range(1, size-1):
        for arity in range(gap+2):
            weighted(size, gap, arity)
assert counts["covered"] and counts["domination"]
print(dict(counts))
