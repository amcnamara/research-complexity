"""Finite checks of simultaneous marking, loss, and induced row restrictions."""

from collections import Counter
from itertools import product
from math import log2
from random import Random

from networks import rank


def instances(p, q, stats):
    n = len(q)
    masks = range(1 << n)
    positions = [[i for i in range(n) if m >> i & 1] for m in masks]
    left = [rank(p[i] for i in indices) for indices in positions]
    right = [rank(q[i] for i in indices) for indices in positions]
    wt = [len(indices) for indices in positions]
    marks = max((m for m in masks if left[m] == right[m] == wt[m]), key=wt.__getitem__)
    target = min(x + y for x, y in zip(left, reversed(right)))
    assert wt[marks] == target
    stats["tested"] += 1
    if target < right[-1]:
        stats["deficient"] += 1
        return
    # Enumerate V as all possible evaluations of the readouts.
    words = {sum(((z & w).bit_count() % 2) << i for i, w in enumerate(q))
             for z in range(1 << max(q).bit_length())}
    assert len(words) == 1 << target
    for s in masks:
        lost = [w for w in words if w & ~s == 0]
        d = target - right[~s]
        assert len(lost) == 1 << d
        # An information set for V intersects S in a spanning set for V[S]^*.
        assert len({w & marks & s for w in lost}) == len(lost)
        assert left[marks & s] == wt[marks & s] >= d
        stats["projections"] += 1
        stats["multi"] += d >= 2


def marking():
    stats = Counter()
    for p in product(range(1, 4), repeat=4):
        for q in product(range(4), repeat=4):
            instances(p, q, stats)
    rng = Random(3128)
    for _ in range(2500):
        instances([rng.randrange(1, 16) for _ in range(7)],
                  [rng.randrange(16) for _ in range(7)], stats)
    print("marking", dict(stats))


def components(edges):
    part = [1 << x for x in range(9)]
    for x, y in edges:
        merged = part[x] | part[y]
        for i in range(9):
            if merged >> i & 1:
                part[i] = merged
    return part


def entropy(part, size):
    return sum(log2(size / c.bit_count()) for c in part) / len(part)


def ternary():
    # Every possible short-pair graph on [3]^2. Each axis has nine pairs.
    edges = [
        [(x, x + d*step) for x in range(9) for d in (1, 2)
         if x // step % 3 + d < 3] for step in (1, 3)
    ]
    kept = [[[e for j, e in enumerate(axis) if mask >> j & 1] for mask in range(512)]
            for axis in edges]
    lines = [[components(es) for es in choices] for choices in kept]
    for axis in (0, 1):
        for mask, line in enumerate(lines[axis]):
            # Average deficiency when fixing the *other* address to its hidden letter.
            assert entropy(line, 3) <= log2(3) * (1 - mask.bit_count()/9) + 1e-12
    tested = 0
    for i, a in enumerate(kept[0]):
        for j, b in enumerate(kept[1]):
            whole = components(a+b)
            upper = log2(3) * (2 - (len(a)+len(b))/9)
            assert entropy(whole, 9) <= upper + 1e-12
            for line in (lines[0][i], lines[1][j]):
                # Each revealed-letter component determines its predecessor
                # and is exactly the fiber of the hidden rows giving that history.
                for c, count in Counter(line).items():
                    assert c.bit_count() == count
                    assert len({whole[x] for x in range(9) if c >> x & 1}) == 1
            tested += 1
    print("ternary row graphs", tested)


if __name__ == "__main__":
    marking()
    ternary()
