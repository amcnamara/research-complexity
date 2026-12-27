"""Finite checks for balanced.md. All comparisons use integers."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial


def plant(m):
    """Unnormalized posterior at the planted address zero."""
    h = m // 4
    post = Counter()
    for subset in combinations(range(m), h):
        if 0 in subset:
            post[subset] += h
        else:
            for rest in combinations(subset, h - 1):
                post[(0,) + rest] += 1
    assert len(post) == comb(m - 1, h - 1) and set(post.values()) == {m}
    return len(post)


def complete(m):
    n = m - m // 4
    b = m // 2 - m // 4
    for s in range(n + 1):
        assert comb(n - s, b) * 4**s <= comb(n, b) * 3**s
    return n + 1


def shift(n):
    for word in product((0, 1), repeat=n):
        moves = list(word)
        holes = []
        excess = peak = 0
        for i, bit in enumerate(word):
            excess += 2 * bit - 1
            peak = max(peak, excess)
            if bit and holes:
                moves[holes.pop()] = 1
                moves[i] = 0
            elif not bit:
                holes.append(i)
        assert sum(a * b for a, b in zip(word, moves)) == peak
    return 2**n


def matchings(cells):
    if not cells:
        yield ()
        return
    for i in range(1, len(cells)):
        for rest in matchings(cells[1:i] + cells[i + 1:]):
            yield ((cells[0], cells[i]),) + rest


def moments(h):
    """Recover the transition counts directly, then check every small event."""
    cells = tuple(range(2 * h))
    points = [frozenset(x) for x in combinations(cells, h)]
    idx = {x: j for j, x in enumerate(points)}
    frames = [tuple(idx[frozenset(a)] for a in product(*pairs))
              for pairs in matchings(cells)]
    n = len(points)
    for i, x in enumerate(points):
        counts = Counter(j for frame in frames if i in frame for j in frame)
        for j, y in enumerate(points):
            assert counts[j] * comb(h, len(x & y)) == factorial(h)
    # Exact conditional second moment at all events through h=2 and at
    # initial segments and all two-point events for h=3.
    if n <= 6:
        events = range(1 << n)
    else:
        events = sorted({(1 << j) - 1 for j in range(n + 1)} |
                        {(1 << i) | (1 << j) for i in range(n) for j in range(i)})
    masks = [sum(1 << j for j in frame) for frame in frames]
    for event in events:
        num = sum((event & mask).bit_count()**2 for mask in masks)
        den = len(masks) * 4**h
        assert num**15 * n**16 <= den**15 * event.bit_count()**16
    return n * n, len(events)


def constants():
    assert 3**5 * 8**5 < 5**4 * 7**5
    for h in range(1, 257):
        c = comb(2 * h, h)
        assert 2 * c**2 >= (2**h * comb(h, h // 2))**2
        assert h * c**2 <= 16**h
    pts = 0
    for t, d, b in product(range(1, 33), range(1, 33), range(33)):
        loss = 45 * (3 * t + d + b + 2)
        k = loss + d + 8
        s = t + d + b
        assert loss <= 135 * s and k <= 140 * s
        assert 4 * (k + 1) <= 2**(150 * s - loss)
        assert k >= t + 1
        pts += 1
    return pts


if __name__ == "__main__":
    print("posterior supports", sum(plant(m) for m in (16, 18, 20)))
    print("avoidance checks", sum(complete(m) for m in range(16, 129, 2)))
    print("shifted supports", sum(shift(n) for n in range(1, 13)))
    print("kernel entries and events", [moments(h) for h in range(1, 4)])
    print("parameter triples", constants())
