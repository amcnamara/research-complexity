"""Finite routing and uniqueness checks. Python constructs sample certificates."""
from collections import Counter
from itertools import product
from functools import cache
from random import Random

rng = Random(261227)


@cache
def edges(n):
    return tuple(tuple(rng.randrange(n//2) for _ in range(12)) for _ in range(n))


def pack(items):
    n = len(items)
    assert n % 2 == 0
    graph = edges(n)
    source = [None]*(n//2)

    def place(i, seen):
        for j in graph[i]:
            if j not in seen:
                seen.add(j)
                if source[j] is None or place(source[j], seen):
                    source[j] = i
                    return True
        return False

    for i, item in enumerate(items):
        if item is not None:
            assert place(i, set())
    assert sorted(i for i in source if i is not None) == [
        i for i, a in enumerate(items) if a is not None]
    assert all(i is None or j in graph[i] for j, i in enumerate(source))
    return [None if i is None else items[i] for i in source]


def replicate(d, h):
    n = 4*h
    keep = []
    present = [i if x else None for i, x in enumerate(d)] + [None]*(n-len(d))
    for j in range(h.bit_length()):
        assert Counter(i for i in present if i is not None) == Counter(
            i for i, x in enumerate(d) if x >= 1 << j)
        keep.append([i if i is not None and d[i] >> j & 1 else None for i in present])
        present = pack([i if i is not None and d[i] >= 2 << j else None for i in present])
    ans = [None]*len(present)
    for j in reversed(range(len(keep))):
        ans = pack(ans + ans + keep[j])
        assert Counter(i for i in ans if i is not None) == Counter({
            i: x >> j for i, x in enumerate(d) if x >> j})
    return ans


def route(a, dest):
    # Switch actual payloads by alternate edge colors, then check all destinations.
    n = len(a)
    if n == 1:
        return a
    inv = [0]*n
    for i, j in enumerate(dest):
        inv[j] = i
    colors = [None]*n
    for i in range(n):
        if colors[i] is not None:
            continue
        stack = [(i, 0)]
        while stack:
            v, c = stack.pop()
            if colors[v] is not None:
                assert colors[v] == c
                continue
            colors[v] = c
            stack.extend([(v ^ 1, 1-c), (inv[dest[v] ^ 1], 1-c)])
    half = []
    for c in (0, 1):
        take = [i for i in range(n) if colors[i] == c]
        half.append(route([a[i] for i in take], [dest[i]//2 for i in take]))
    return [half[colors[inv[i]]][i//2] for i in range(n)]


def trial(d):
    h = 1 << (max(len(d), sum(d))-1).bit_length()
    tables = replicate(d, h)
    packets = [(i, j) for i, m in enumerate(d) for j in range(m)]
    size = 4*h
    while size < len(d)*max(d):
        size *= 2
    small = packets + [None]*(size-len(packets))
    rng.shuffle(small)
    while len(small) > len(tables):
        small = pack(small)
    free = {}
    for j, t in enumerate(tables):
        free.setdefault(t, []).append(j)
    dest = [free[x[0] if x is not None else None].pop() for x in small]
    moved = route(small, dest)
    assert all(moved[j] == small[i] for i, j in enumerate(dest))
    assert sorted(x for x in moved if x is not None) == packets
    assert [x[0] if x is not None else None for x in moved] == tables


def isolation(n):
    # Use explicit small prefix codes and exhaust all nonempty request sets.
    masks = []
    for _ in range(4*n.bit_length()):
        mask = 0
        for i in rng.sample(range(n), n):
            mask |= 1 << i
            masks.append(mask)
    def bit(m, x):
        return (m & x).bit_count() % 2
    distance = min(sum(bit(m, x) for m in masks) for x in range(1, 2**n))
    assert distance * 2**21 >= len(masks)
    outstanding = set(range(1, 1 << (1 << n)))
    for t in range(1, 501):
        passers = [(1 << (1 << n))-1]
        for _ in range(n+3):
            v = 0
            for _ in range(64):
                if rng.randrange(2):
                    v ^= rng.choice(masks)
            b = rng.randrange(2)
            passers.append(passers[-1] & sum(1 << x for x in range(1 << n)
                                               if bit(v, x) == b))
        outstanding = {s for s in outstanding
                       if (s & passers[(s.bit_count()-1).bit_length()+3]).bit_count() != 1}
        if not outstanding:
            return len(masks), distance, t
    raise AssertionError(len(outstanding))


if __name__ == "__main__":
    for d in product(range(5), repeat=5):
        trial(d)
    for _ in range(100):
        d = [0]*128
        for _ in range(200):
            d[rng.randrange(128)] += 1
        d[rng.randrange(128)] += 56
        trial(d)
    print("demand patterns", 5**5, "larger", 100)
    for n in range(1, 5):
        print("bits", n, "sets", (1 << (1 << n))-1, "length distance trials", isolation(n))
