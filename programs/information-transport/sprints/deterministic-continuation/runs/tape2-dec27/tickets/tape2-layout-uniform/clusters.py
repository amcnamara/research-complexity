"""Grid averaging with many packets from one chunk, including repeated sites."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def profile(row, s, width):
    """Sum of the positive parts of W minus each position's best diameter."""
    ordered = sorted(row)
    minima = [width]*len(row)
    for i in range(len(row)-s+1):
        diameter = ordered[i+s-1] - ordered[i]
        for u in range(i, i+s):
            minima[u] = min(minima[u], diameter)
    return sum(width - d for d in minima)


def check(rows, s, width, k, stats):
    q = len(rows[0])
    mass = sum(profile(row, s, width) for row in rows)
    total = 0
    for shift in range(width):
        buckets = defaultdict(list)
        for i, row in enumerate(rows):
            for x, v in enumerate(row):
                buckets[(v+shift)//width, i].append((i, x))
        packets = []
        count = 0
        for key, group in sorted(buckets.items()):
            if len(group) >= s:
                count += len(group)
                packets.extend((key[0], group[p:p+s]) for p in range(0, len(group)-s+1, s))
        total += count
        assert count <= 2*s*len(packets)
        owners = defaultdict(list)
        for index, (tile, packet) in enumerate(packets):
            owners[tile].extend((i*q+x, index//k) for i, x in packet)
        assert all(part == sorted(part) for part in owners.values())
        for first in range(0, len(packets)-k+1, k):
            group = packets[first:first+k]
            assert len(set(pos for _, packet in group for pos in packet)) == k*s
            if len({packet[0][0] for _, packet in group}) < k:
                stats['groups_with_repeated_chunk'] += 1
            stats['groups'] += 1
        stats['grids'] += 1
    assert mass <= total
    stats['strict'] += mass < total
    stats['paths'] += 1


def main():
    stats = Counter()
    for sites in product((-4, -1, 0, 2, 3), repeat=4):
        for s in (2, 3, 4):
            for w in (1, 2, 5):
                check([sites], s, w, 2, stats)
    rng = Random(74)
    for _ in range(400):
        q = rng.choice([8, 16, 32])
        rows = [[rng.randrange(-11, 12) for _ in range(q)] for _ in range(10)]
        check(rows, rng.randrange(2, q//2+1), rng.randrange(2, 20), 3, stats)
    # Linear polynomials mod a prime supply a separate intersection stress test.
    # The arithmetic here tests the degree-one hypothesis only.
    p = 61
    for _ in range(1000):
        s, k = 16, 4
        support = [(a, b, x) for a, b in product(range(2), repeat=2) for x in range(p)]
        groups = []
        for a, b in product(range(2), repeat=2):
            low = rng.sample([x for u, v, x in support if (u,v) == (a,b)], 2*s)
            for at in (0, s):
                groups.append({(x, (a*x+b) % p) for x in low[at:at+s]})
        chosen = rng.sample(groups, k)
        assert all(len(c & e) <= 1 for i,c in enumerate(chosen) for e in chosen[:i])
        assert len(set.union(*chosen)) >= k*s - k*(k-1)//2
        stats['projection_groups'] += 1
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    main()
