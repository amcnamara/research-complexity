"""Replay every charge, including words below the asymptotic count threshold."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

from selector import layer
from variation import forbidden, matchings


RAND = Random(5811)


def check(k, pairs, S, split):
    size = 1 << k
    assert len(set(S)) == len(S)
    assert not any(forbidden(u, v, pairs) for u, v in combinations(sorted(S), 2))
    prefixes = {j: {w//j for w in S} for _, j in pairs}
    assert pairs == tuple(sorted(pairs, reverse=True))
    starts = [i for i, _ in pairs]
    moving = starts[split:]
    marked = {}
    objects = []
    for w in S:
        one = [a for a, (i, j) in enumerate(pairs)
               if w & i and w & j and (w//j ^ 1) in prefixes[j]]
        zero = [a for a, (i, j) in enumerate(pairs)
                if not w & i and not w & j and (w//j ^ 1) in prefixes[j]]
        for a in one:
            if a >= split:
                continue
            y = w ^ starts[a]
            assert y not in marked
            marked[y] = a+1
            for b, c in product(one, zero):
                if min(b, c) >= split:
                    objects.append((w, a, b, c))
    f = [marked.get(z, 0) for z in range(size)]
    for i in moving:
        for z in range(size):
            f[z] = max(f[z], f[z | i])
    assert all(f[z] == a for z, a in marked.items())
    lower, upper = {}, {}
    paid = defaultdict(set)
    counts = Counter()
    for w, a, b, c in objects:
        y = w ^ starts[a]
        z = y ^ starts[b]
        t = y ^ starts[c]
        x = t ^ starts[b]
        assert z < y < t and z < x < t
        assert f[z] >= f[y] >= f[t] and f[z] >= f[x] >= f[t]
        assert lower.setdefault((z, f[y]), y) == y
        assert upper.setdefault((t, f[y]), y) == y
        if f[y] >= f[x]:
            edge = z, x
            pos = True, f[y]
            counts["tie" if f[y] == f[x] else "strict lower"] += 1
        else:
            edge = x, t
            pos = False, f[y]
            counts["upper"] += 1
        assert pos not in paid[edge]
        paid[edge].add(pos)
    variation = signed = cap = 0
    for u in range(size):
        signed += f[u]*sum(1 if not u & i else -1 for i in moving)
        for i in moving:
            if not u & i:
                v = u | i
                h = f[u]-f[v]
                assert h >= 0
                hits = paid.get((u, v), set())
                assert sum(int(lo) for lo, _ in hits) <= h+1
                assert sum(int(not lo) for lo, _ in hits) <= h
                assert len(hits) <= 2*h+1
                if h and len(hits) > h+1:
                    counts["needs both sides"] += 1
                if h and len(hits) == 2*h+1:
                    counts["tight with h positive"] += 1
                cap += 2*h+1
                variation += h
    assert variation == signed
    assert variation**2 <= size**2 * split**2 * len(moving)
    assert sum(map(len, paid.values())) == len(objects) <= cap
    assert cap == 2*variation+(size//2)*len(moving)
    counts["squares"] = len(objects)
    counts["families"] = 1
    return counts


def trials():
    total = Counter()
    for k in (6, 8, 10):
        masks = [1 << i for i in reversed(range(k))]
        choices = list(matchings(masks))
        if k == 10:
            choices = RAND.sample(choices, 12)
        for pairs in choices:
            order = list(range(1 << k))
            RAND.shuffle(order)
            words = []
            for x in order:
                if all(not forbidden(min(x, y), max(x, y), pairs) for y in words):
                    words.append(x)
            for split in range(1, k//2-1):
                total += check(k, pairs, words, split)
    print("greedy interleavings", dict(total))
    assert min(total["upper"], total["tie"], total["strict lower"]) > 0


def central():
    total = Counter()
    for r in range(3, 8):
        top = 1 << (2*r-1)
        words = [int(''.join(map(str, u)), 2)*(1 << r)+v
                 for u in layer(r) for v in range(1 << r)]
        for shift in (0, r//2, -1):
            pairs = tuple((top >> i, top >> (r+((i+shift) % r if shift >= 0 else r-1-i)))
                          for i in range(r))
            total += check(2*r, pairs, words, r//2)
    print("weighted level", dict(total))


if __name__ == "__main__":
    trials()
    central()
