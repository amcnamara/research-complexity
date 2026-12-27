"""Finite cardinality checks for boundary.md. No machine simulation."""

from collections import Counter, defaultdict
from itertools import product


def labels(x, n):
    return sum((sum((x >> j) & 1 for j in range(i)
                    if (i-j).bit_count() == 1) % 2) << i for i in range(n))


def splice(a, b, side):
    return tuple((s & side) | (t & ~side) for s, t in zip(a, b))


def verify(n):
    H = [(x, labels(x, n)) for x in range(1 << n)]
    honest = set(H)
    all_products = {}
    syndrome = {}
    examples = 0
    for side in range(1 << n):
        log = Counter(splice(a, b, side) for a, b in product(H, repeat=2))
        block = defaultdict(list)
        for x, a in H:
            block[(a & side) ^ labels(x & side, n)].append((x, a))
        r = len(block).bit_length()-1
        f = 1 << (n-r)
        assert 1 << r == len(block)
        assert set(log.values()) == {f}
        assert len(log) == 1 << (n+r)
        assert set(len(c) for c in block.values()) == {f}
        all_products[side] = set(log)
        syndrome[side] = set(block)

        # Attain (2) and (3) with whole signature classes.
        groups = list(block.values())
        for j in range(r+1):
            t = 1 << j
            enlargement = set(honest)
            for start in range(0, len(groups), t):
                chosen = sum(groups[start:start+t], [])
                outcomes = {splice(a, b, side) for a, b in product(chosen, repeat=2)}
                assert len(outcomes - honest) == t*(t-1)*f
                assert len(chosen)**2 == f * (len(chosen) + len(outcomes - honest))
                enlargement.update(outcomes)
                examples += 1
            assert len(enlargement) == len(H)*t

    pairs = 0
    for s, t in product(range(1 << n), repeat=2):
        assert len(all_products[s] | all_products[t]) == len(H)*len(syndrome[s] | syndrome[t])
        pairs += 1
    return examples, pairs


def nested():
    for p in range(1, 5):
        n = 1 << p
        w = [(i ^ (i >> 1)).bit_count() for i in range(n)]
        union = set()
        for sign in (-1, 1):
            order = sorted(range(n), key=lambda i: (w[i], sign*i))
            side = 0
            for i in order:
                side |= 1 << i
                cross = [(labels(1 << k, n) & side) ^ labels((1 << k) & side, n)
                         for k in range(n)]
                space = {0}
                for col in cross:
                    assert all(abs(w[i]-w[j]) <= 2 for j in range(n) if col >> j & 1)
                    space |= {a ^ col for a in space}
                union |= space
        assert len(union) <= 1 << (n-1)
        print(f"n={n}, union of images={len(union)}, singleton product factor={1 << (n-1)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    totals = [verify(n) for n in range(1, 7)]
    print("Sharp single-class examples and ordered pairs of partitions:",
          *(sum(column) for column in zip(*totals)))
    nested()
