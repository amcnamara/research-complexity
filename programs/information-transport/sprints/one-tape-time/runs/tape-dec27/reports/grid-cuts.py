"""Finite checks for the hour-four common-positive control. No gate tests."""
from itertools import product


def targets(k, v):
    a, b = divmod(v, k)
    return (v, ((a+2*b) % k)*k+b, ((a+2*b+1) % k)*k+b,
            a*k+(b+2*a) % k, a*k+(b+2*a+1) % k)


def geometry(k):
    p = k*k
    bundles = [targets(k, v) for v in range(p)]
    for port in zip(*bundles):
        assert sorted(port) == list(range(p))
    for side in range(2):
        def position(v):
            a, b = divmod(v, k)
            return v if side else b*k+a

        cols = (0, 3, 4) if side else (0, 1, 2)
        stops = [position(row[j]) for row in bundles for j in cols]
        stops += [position(v) for v in range(p)]
        assert sum(abs(a-b) for a, b in zip(stops, stops[1:])) <= 8*k*p
    return bundles


def cuts(k):
    p = k*k
    bundles = geometry(k)
    edges = [(v, w) for v, row in enumerate(bundles) for w in row[1:]]
    worst = len(edges)
    for mask in range(1, 1 << p):
        a = mask.bit_count()
        if a > p//2:
            continue
        e = sum(((mask >> v) ^ (mask >> w)) & 1 for v, w in edges)
        # Centered 0/1 indicator, V <= 28 D.
        assert 28*p*e >= a*(p-a)
        worst = min(e, worst)
    return worst


def projections():
    counts = []
    for p in (2, 4):
        n = 1 << p
        shapes = [(a, b) for a in range(n) for b in range(n) if a | b == n-1]
        for mask in range(1, 1 << n):
            seeds = [u for u in range(n) if mask >> u & 1]
            sizes = [len({u & a for u in seeds}) for a in range(n)]
            for a, b in shapes:
                assert sizes[a]*sizes[b] << (p-(a & b).bit_count()) >= len(seeds)**2
        counts.append(len(shapes)*((1 << n)-1))
    return counts


def joint():
    k = 2
    p = k*k
    grid = geometry(k)
    yes = [set(), set()]
    for y in product(range(2), repeat=p):
        for side in range(2):
            chosen = (0, 3, 4) if side else (0, 1, 2)
            for spare in product(range(2), repeat=2*p):
                free = iter(spare)
                word = tuple(y[row[j]] if j in chosen else next(free)
                             for row in grid for j in range(5)) + y
                yes[side].add(word)
    common = yes[0] & yes[1]
    assert all(len(b) == 2**(3*p) for b in yes)
    assert common == {tuple(y[w] for row in grid for w in row)+y
                      for y in product(range(2), repeat=p)}
    return len(yes[0]), len(yes[1]), len(common)


if __name__ == '__main__':
    print("selector sizes and intersection", joint())
    print("minimum directed cut counts", [cuts(k) for k in (2, 3, 4)])
    for k in range(2, 65):
        geometry(k)
    print("projection tests", projections())
