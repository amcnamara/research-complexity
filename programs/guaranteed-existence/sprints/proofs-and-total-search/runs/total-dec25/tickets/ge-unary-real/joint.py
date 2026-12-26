"""Exact checks for all signed refinements of small optional links and path graphs."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial


def parts(mask):
    full = mask
    while True:
        yield mask
        if not mask:
            return
        mask = (mask-1) & full


def elem(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def sign(mask):
    return (-1)**mask.bit_count()


def beta(n, s, d):
    return F((-1)**d*(n+1), (n+1-s)*comb(n-s, d))


def injection_check(n):
    for s in range(n+1):
        for d in range(n-s+1):
            z = sum((-1)**j*comb(d, j)*F(n+1, n+1-s-j) for j in range(d+1))
            assert z == beta(n, s, d) and abs(z) <= 2**s
    # Empty edge set of an injection refers to the all-zero underlying word.
    full = (1 << n)-1
    signed = defaultdict(F)
    for image in permutations(range(n+1), n):
        for mask in parts(full):
            edges = frozenset((image[j], j) for j in range(n) if mask >> j & 1)
            signed[edges] += beta(n, len(edges), n-len(edges))/factorial(n+1)
    assert sum(signed.values()) == 1
    marked = [{edges: z for edges, z in signed.items()
               if z and all(i != p for i, _ in edges)} for p in range(n+1)]
    for p in range(n+1):
        expected = defaultdict(F)
        for image in permutations([i for i in range(n+1) if i != p]):
            for mask in parts(full):
                edges = frozenset((image[j], j) for j in range(n) if mask >> j & 1)
                expected[edges] += F(sign(full ^ mask), factorial(n))
        assert marked[p] == expected
    return signed


def optional(n, signed):
    # Cut positions start at zero. The first bit on the left is a constant.
    variables = [(side, i, k) for side in (0, 1) for i in range(n+1-side)
                 for k in range(1-side, n+side)]
    if n >= 3:
        panel = [(0, 0, 1), (1, 0, 1), (0, n, n-1), (1, 0, n),
                 (0, 1, 1), (1, 1, 1)] + [(1, v, 0) for v in range(n)]
    else:
        panel = variables
    assert len(set(panel)) == len(panel)
    table = defaultdict(F)
    for edges, w in signed.items():
        def value(side, i, k):
            return any(e[side] == i and e[1-side] >= k for e in edges)
        mask = sum(1 << i for i, v in enumerate(panel) if value(*v))
        table[mask] += w
    def desc(side, v, k):
        return (side, v, k), (side, v, k+1)
    index = {x: j for j, x in enumerate(panel)}
    sources = set()
    # Include ascents and all explicit descent mismatch patterns fitting this panel.
    def save(l):
        p, r = 0, 0
        for (s, v, k), b in l:
            if k == 0 and not s:
                if not b:
                    return
            elif k == n+s:
                if b:
                    return
            elif (s, v, k) not in index:
                return
            elif b:
                p |= 1 << index[s, v, k]
            else:
                r |= 1 << index[s, v, k]
        sources.add((p, r))
    for u in range(n+1):
        for v in range(n):
            x, y = desc(0, u, v), desc(1, v, u)
            for pair in (x, y):
                save(zip(pair, (0, 1)))
            for pattern in product(range(2), repeat=4):
                if (pattern[:2] == (1, 0)) != (pattern[2:] == (1, 0)):
                    save(zip(x+y, pattern))
    peak, count = F(0), 0
    for mask in parts((1 << len(panel))-1):
        w = mask.bit_count()
        cells = defaultdict(F)
        for p, z in table.items():
            cells[p & mask] += z
        for pp in parts(mask):
            nn = mask ^ pp
            a = abs(cells[pp])
            assert a <= 2**w
            if any((p & pp) == p and (r & nn) == r for p, r in sources):
                count += 1
                assert a <= 1 and (not a or w >= n)
                peak = max(peak, a / 2**w)
    assert 0 < peak <= F(1, 2**n)
    if n >= 2:
        assert peak == F(1, 2**(n+2))
    print('optional, bits tested, legal masks, lifted peak', n, len(panel), count, peak)


def graph(pred, verbose=False):
    """Input vertices in topological order. Only one sink, at the end."""
    size = len(pred)
    source = sum(1 << j for j, p in enumerate(pred) if not p)
    full = (1 << size)-1
    seen, reach, path = [], [], []
    for H in range(1 << size):
        visited = 1 << (size-1)
        for j in reversed(range(size)):
            if (visited & ~H) >> j & 1:
                visited |= pred[j]
        seen.append(visited)
        reach.append(source & visited & ~H)
        path.append(int(bool(reach[-1])))
    rank = {i: min(1+h.bit_count() for h in range(1 << size) if reach[h] == i)
            for i in elem(source)}
    front = {}
    for i in elem(source):
        for bits in parts(full ^ i):
            # First tested vertex on every path from another source.
            arrived = source ^ i
            for j, p in enumerate(pred):
                if arrived & ~bits & p:
                    arrived |= 1 << j
            front[i, bits] = arrived & bits
    peak = {i: F(0) for i in rank}
    count = cancelled = 0
    for mask in parts(full):
        w = mask.bit_count()
        for pos in parts(mask):
            neg = mask ^ pos
            value = sum(sign(h)*path[pos | h] for h in parts(neg))
            assert abs(value) <= 2**neg.bit_count()
            if pos >> (size-1) or any(p and (p & pos) == p and neg >> j & 1
                                      for j, p in enumerate(pred)):
                assert value == 0
            for i in elem(source & neg):
                count += 1
                D, free = front[i, mask ^ i], neg ^ i
                survived = 0
                for h in parts(free):
                    H = pos | h
                    if reach[H] != i:
                        continue
                    assert D.bit_count() >= rank[i]-1 and reach[D] == i
                    missing = free & ~seen[H]
                    if missing:
                        flipped = H ^ (missing & -missing)
                        assert reach[flipped] == i and seen[flipped] == seen[H]
                        cancelled += 1
                    else:
                        assert (D & H) == D
                        survived += sign(h)
                assert value == survived
                peak[i] = max(peak[i], F(abs(value), 2**w))
    for i in rank:
        assert peak[i] == F(1, 2**rank[i])
    if verbose:
        print('path vertices, ranks, source tests, paired masks, peak',
              size, sorted(set(rank.values())), count, cancelled, max(peak.values()))
    return count, cancelled


def pyramid(n):
    nodes = [(i, i+r) for r in range(n) for i in range(n-r)]
    return [0 if i == j else (1 << nodes.index((i+1, j))) | (1 << nodes.index((i, j-1)))
            for i, j in nodes]


if __name__ == '__main__':
    for n in (1, 2, 3, 4, 5):
        signed = injection_check(n)
        if n <= 4:
            optional(n, signed)
    for side in (2, 3, 4):
        graph(pyramid(side), True)
    total = tests = paired = 0
    for order in range(2, 6):
        for pred in product(*(range(1 << j) for j in range(order))):
            used = 0
            for p in pred:
                used |= p
            if used == (1 << (order-1))-1:
                a, b = graph(pred)
                tests += a
                paired += b
                total += 1
    print('ordered one-sink DAGs, source tests, paired masks', total, tests, paired)
