"""Small explicit equality configurations, parity covers and communication counts."""

from collections import defaultdict
from itertools import combinations, product
from math import comb


def instances(d, x, y, z):
    # Each name describes one row of at most four active incidences.
    # Other coordinates in the four-bit tuple are zero.
    rows = {}

    def put(name, edges, values):
        assert len(edges) <= 4 and name not in rows
        rows[name] = (edges, set(values))

    put('end', ['s0'], [(1,)])
    for i in range(4):
        put(f'stem{i}', [f's{i}', f's{i+1}'], [(0, 0), (1, 1)])
    put('join', ['s4', 'u', 't0'], [(u ^ t, u, t) for u, t in product(range(2), repeat=2)])
    put('hard', ['u'], [(u,) for u in range(z+1)])
    for i in range(d):
        links = [f't{i}', f'p{i}', f'q{i}'] + ([f't{i+1}'] if i+1 < d else [])
        put(f'copy{i}', links, [(0,)*len(links), (1,)*len(links)])
        for label, root in ((x, 'p'), (y, 'q')):
            bit = label >> i & 1
            put(f'{root}{i}', [f'{root}{i}', f'{root}b{i}', f'{root}a{i}'],
                [(0, 0, 0), (1, bit, 1-bit)])
        # A comparison path can pass an independent alternative request.
        put(f'link{i}', [f'pb{i}', f'qb{i}', f'pa{i}', f'qa{i}'],
            [(b, b, a, c) for b, a, c in product(range(2), repeat=3)])
    ends = defaultdict(list)
    for node, (edges, _) in rows.items():
        for e in edges:
            ends[e].append(node)
    assert all(len(v) == 2 for v in ends.values())
    return rows, ends


def routed(d, x, y, u, t):
    val = {f's{i}': 1 for i in range(5)}
    val['u'] = u
    for i in range(d):
        val[f't{i}'] = t
        for label, root in ((x, 'p'), (y, 'q')):
            val[f'{root}{i}'] = t
            val[f'{root}b{i}'] = t & (label >> i)
            val[f'{root}a{i}'] = t-val[f'{root}b{i}']
    return val


def misses(rows, val):
    return {n for n, (edges, vs) in rows.items()
            if tuple(val.get(e, 0) for e in edges) not in vs}


def cover(rows, ends, x, y):
    # A disagreeing pair, its sole active branch, the junction and the stem.
    i = ((x ^ y) & -(x ^ y)).bit_length()-1
    on = 'p' if x >> i & 1 else 'q'
    slopes = {f's{j}' for j in range(5)} | {f't{j}' for j in range(i+1)}
    slopes |= {'u', f'{on}{i}', f'pb{i}', f'qb{i}'}
    # Move the single local defect at end to the fixed charge at link0.
    offsets = {f's{j}' for j in range(5)} | {'t0', 'p0', 'pb0'}
    table = {e: (int(e in offsets), int((e in offsets) ^ (e in slopes))) for e in ends}
    for n, (edges, vs) in rows.items():
        for v in vs:
            assert sum(table[e][a] for e, a in zip(edges, v)) % 2 == (n == 'link0')


def physical():
    count = no = regions = 0
    for d in range(1, 4):
        for z in range(2):
            weights = set()
            for x, y in product(range(2**d), repeat=2):
                rows, ends = instances(d, x, y, z)
                weights.add(sum(len(v) for _, v in rows.values()))
                yes = any(not misses(rows, routed(d, x, y, u, t))
                          for u, t in product(range(2), repeat=2))
                assert yes == (bool(z) or x == y)
                if not yes:
                    cover(rows, ends, x, y)
                    no += 1
                # Every region on at most three rows misses a stem equality.
                # Each such omission has a witness with this one failed row.
                for i in range(4):
                    assert misses(rows, {f's{j}': 1 for j in range(i+1)}) == {f'stem{i}'}
                assert misses(rows, {}) == {'end'}
                for size in range(1, 4):
                    for sub in combinations(rows, size):
                        j = next(t for t in range(4) if f'stem{t}' not in sub)
                        if 'end' in sub:
                            # Response would require s_j = 1 at first omitted equality.
                            assert not set(ends[f's{j}']).issubset(sub)
                        regions += 1
                count += 1
            assert len(weights) == 1
    print('physical configurations, table covers, regions', count, no, regions)


def messages():
    n = 0
    for m in range(1, 7):
        for sizes in product(range(4), repeat=m):
            if 4*m <= 3*sum(sizes) <= 5*m:
                assert 6*sum(i >= 2 for i in sizes) >= m
                assert 6*sum(i < 2 for i in sizes) >= m
                n += 1
    print('balanced triple sizes', n)
    counts = probes = 0
    for d in range(1, 9):
        for r in range(6):
            def lists(total, slots):
                if not slots:
                    return 1
                return sum(lists(total-i, slots-1) for i in range(total+1))
            assert lists(d, r) == comb(d+r, r)
            counts += 1
        for q in range(d+1):
            rows = set()
            for word in range(2**d):
                for j in range(q+1):
                    for pos in combinations(range(d), j):
                        rows.add(tuple((i, word >> i & 1) for i in pos))
            assert len(rows) == sum(comb(d, j)*2**j for j in range(q+1))
            probes += 1
    print('counter and probe ranges', counts, probes)


def guards():
    # On the toy one-bit hard arm take a separate filter per label pair.
    # A single known failure is easy. The all-pairs conjunction recovers z.
    n = 0
    for d in range(1, 7):
        for z in range(2):
            passes = []
            for x, y in product(range(2**d), repeat=2):
                test = all(any((x >> j & 1) == b == (y >> j & 1) for b in (0, 1))
                           for j in range(d))
                passes.append(bool(z or test))
                assert passes[-1] == (z or x == y)
                n += 1
            assert all(passes) == z
    print('easy guard comparisons', n)


if __name__ == '__main__':
    physical()
    messages()
    guards()
