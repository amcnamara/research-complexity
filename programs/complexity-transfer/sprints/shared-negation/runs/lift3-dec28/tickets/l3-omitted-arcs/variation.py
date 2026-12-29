"""Pair restriction, prefix tree and ordered variation on finite word sets."""
from collections import defaultdict
from itertools import combinations
from random import Random

RAND = Random(7193)


def matchings(bits):
    if not bits:
        yield ()
        return
    i = bits[0]
    for j in bits[1:]:
        for tail in matchings([b for b in bits[1:] if b != j]):
            yield ((i, j),) + tail


def forbidden(x, y, pairs):
    # Masks i,j have weights 2^(k-1-index). Assumes x < y.
    gains = y & ~x
    losses = x & ~y
    return any(losses & j and gains & -2*j == i for i, j in pairs)


def check(k, pairs, words):
    if not words:
        return
    starts = [i for i, _ in pairs]
    later = starts[len(starts)//2:]
    cut = len(starts)-len(later)
    size = 1 << k
    total = 0
    branches = {b: {w//b for w in words} for b in [1 << t for t in range(k)]}
    side = {}
    marks = defaultdict(list)
    counted = 0
    for w in words:
        forced = sum((w//b ^ 1) not in s for b, s in branches.items())
        total += 1 << forced
        usable = [a for a, (i, j) in enumerate(pairs)
                  if w & i and w & j and w//j-1 in branches[j]]
        for a in usable:
            z = w ^ starts[a]
            assert z not in side
            side[z] = a
        for a in usable:
            for b in usable:
                if a < cut <= b:
                    marks[w ^ starts[a] ^ starts[b]].append((a, b))
                    counted += 1
    assert total == size
    f = [0]*size
    for z, a in side.items():
        if a < cut:
            f[z] = a+1
    for b in later:
        for z in range(size):
            f[z] = max(f[z], f[z | b])
    assert all(f[z] == a+1 for z, a in side.items() if a < cut)
    lhs = rhs = clock = double = 0
    for z in range(size):
        ts = marks.get(z, [])
        t = len(ts)
        double += t
        assert len({a for a, _ in ts}) == t == len({b for _, b in ts})
        assert all(f[z | starts[b]] == a+1 for a, b in ts)
        diffs = [f[z]-f[z | b] for b in later if not z & b]
        assert all(d >= 0 for d in diffs)
        assert t*(t-1)//2 <= sum(diffs)
        lhs += t*(t-1)//2
        rhs += sum(diffs)
        clock += f[z]*sum(1 if not z & b else -1 for b in later)
    assert counted == double
    assert lhs <= rhs == clock
    assert rhs**2 <= size**2 * cut**2 * len(later)
    return max(map(len, marks.values()), default=0)


def exhaustive():
    families = pairs_count = traps = 0
    for pairs in matchings([8, 4, 2, 1]):
        edges = [(x, y) for x, y in combinations(range(16), 2)
                 if forbidden(x, y, pairs)]
        pairs_count += len(edges)
        for subset in range(1 << 16):
            if any(subset >> x & subset >> y & 1 for x, y in edges):
                continue
            check(4, pairs, [x for x in range(16) if subset >> x & 1])
            families += 1
        for x, y, z in combinations(range(16), 3):
            if ((x, z) in edges and (x, y) not in edges and (y, z) not in edges):
                traps += 1
    assert traps
    # 0111,1000 drop two intervening bits and the endpoint.
    assert forbidden(7, 8, [(8, 1)])
    print("four bits: families, forbidden pairs, consecutive traps",
          families, pairs_count, traps)


def sampled():
    cases = 0
    best = 0
    for k in (6, 8):
        for matching in matchings([1 << i for i in reversed(range(k))]):
            pool = list(range(1 << k))
            for _ in range(2):
                RAND.shuffle(pool)
                words = []
                for x in pool:
                    if all(not forbidden(min(x, y), max(x, y), matching)
                           for y in words):
                        words.append(x)
                assert not any(forbidden(x, y, matching)
                               for x, y in combinations(sorted(words), 2))
                best = max(best, check(k, matching, words))
                cases += 1
    print("all matchings on six and eight bits: trials, largest star", cases, best)


def large_star(n):
    # Each of the n neighboring labels must occur at the same base.
    k = 4*n
    pairs = [(1 << (k-i-1), 1 << (2*n-i-1)) for i in range(2*n)]
    z = (1 << (2*n))-1
    words = []
    for i in range(n):
        x = z | pairs[i][0] | pairs[i+n][0]
        words.extend([x, x ^ pairs[i][1], x ^ pairs[i+n][1]])
    assert not any(forbidden(x, y, pairs) for x, y in combinations(sorted(words), 2))
    assert check(k, pairs, words) == n
    print("forced simultaneous neighboring labels", n)


if __name__ == "__main__":
    exhaustive()
    sampled()
    large_star(4)
