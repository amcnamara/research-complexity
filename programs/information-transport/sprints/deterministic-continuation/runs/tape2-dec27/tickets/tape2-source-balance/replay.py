"""Finite tests of the exposure and locality claims only. No decision algorithm."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import ceil, isqrt
from operator import xor
from functools import reduce


def mul(x, y):
    """Polynomial basis, X^4 + X + 1."""
    t = 0
    while y:
        if y & 1:
            t ^= x
        y >>= 1
        x <<= 1
        if x >= 16:
            x ^= 19
    return t


def power(x, n):
    return reduce(mul, [x] * n, 1)


def moments(column, p):
    return tuple(reduce(xor, (mul(power(x, e), y)
                              for x, y in enumerate(column)), 0)
                 for e in range(p))


def row_differences():
    for x in range(1, 16):
        assert {mul(x, y) for y in range(16)} == set(range(16))
    k, p = 6, 2
    survivors = Counter()
    tested = Counter()
    for h in range(1, p + 2):
        for rows in combinations(range(k), h):
            for entries in product(range(1, 16), repeat=h):
                col = [0] * k
                for r, entry in zip(rows, entries):
                    col[r] = entry
                msg = moments(col, p)
                tested[h] += 1
                # The last slab would serialize these bits in crossing states.
                states = [s >> j & 1 for s in msg for j in range(4)]
                if not any(states):
                    survivors[h] += 1
    assert survivors == {3: 20 * 15}
    print("changed rows, tested, undetected",
          [(h, tested[h], survivors[h]) for h in tested])


def windows(offsets, data, width):
    """Return the fixed anchored cursors, port cursors and two storage streams."""
    assert len(data) == len(offsets) * width
    pos = 0
    edges, nears, fars, visit_sizes = [], [], [], []
    for v in offsets:
        assert 0 <= v < width
        start = pos
        near, far = [], []
        for j in range(width):
            if j < v:
                near.append((pos, data[pos]))
                pos += 1
        out = pos
        far.append((pos, data[pos]))
        pos += 1
        back = pos
        for j in range(width):
            if j > v:
                near.append((pos, data[pos]))
                pos += 1
        assert pos == start + width
        edges.extend([out, back])
        visit_sizes.extend([out - start, back - out, pos - back])
        nears.extend(near)
        fars.extend(far)
    assert sorted(nears + fars) == list(enumerate(data))
    assert all(a <= b for a, b in zip(edges, edges[1:]))
    assert sum(visit_sizes) == pos
    # Merge the consecutive near portions meeting between trips.
    visits = [edges[0]] + [b - a for a, b in zip(edges, edges[1:])]
    visits.append(pos - edges[-1])
    assert sum(visits) == pos
    assert tuple(e - i * width for i, e in enumerate(edges[::2])) == offsets
    return tuple(edges), tuple(visits), tuple(i for i, _ in nears)


def offsets_test():
    width, m = 8, 3
    lists = [set(), set(), set()]
    data = [int(j % 5 < 2) for j in range(m * width)]
    for offsets in product(range(width), repeat=m):
        for seen, record in zip(lists, windows(offsets, data, width)):
            seen.add(record)
    assert all(len(c) == width**m for c in lists)
    print("distinct edge, length, near-position lists", [len(c) for c in lists])


def private_test():
    # One row per chunk. The data chunks have polynomials 0, 1.
    # The next slab has polynomials X, X+1. This is a projection control,
    # not the length-specific ordering of the asymptotic address map.
    chunks = [[(x, f(x)) for x in range(16)]
              for f in (lambda x: 0, lambda x: 1, lambda x: x, lambda x: x ^ 1)]
    first, second, third, fourth = chunks
    private = sorted(set(first) - set(second + third + fourth))
    assert len(private) == 14
    seed = {z: z[0] & 1 for ch in chunks for z in ch}
    data = [seed[z] for z in third + fourth]
    records = set()
    ports = defaultdict(Counter)
    for values in product((0, 1), repeat=len(private)):
        seed.update(zip(private, values))
        assert data == [seed[z] for z in third + fourth]
        offsets = tuple(seed[a] ^ seed[b] for a, b in zip(first, second))
        edges, visits, near = windows(offsets, data, 2)
        records.add(near)
        # Give four actual exposed bits for free, a finite side-label test.
        ports[tuple(data[j] for j in edges[::8])][visits] += 1
    assert len(records) == 1 << 14
    assert all(max(hist.values()) == 1 for hist in ports.values())
    assert min(map(len, ports.values())) >= (1 << 10)
    print("private bits, lists, labels, minimum conditional support",
          len(private), len(records), len(ports), min(map(len, ports.values())))


def layouts():
    # Scale down only the dimensions. The zone for a given row is D cells.
    D, K, H = 64, 8, 4
    where = {(s, r, j): r * D + s * H + j
             for s, r, j in product(range(K), range(K), range(H))}
    assert len(set(where.values())) == len(where)
    cases = 0
    for width in (1, D // 2, D - 1, D, D + 1, 2 * D, 3 * D):
        for shift in range(width):
            slots = defaultdict(set)
            for (s, r, j), place in where.items():
                slots[s, (place + shift) // width].add(r)
            assert max(map(len, slots.values())) <= ceil(width / D) + 2
            # Every candidate grid separates the near and far sites.
            near = set((j + shift) // width for j in range(D))
            far = set((j + shift) // width for j in range(6 * D, 7 * D))
            assert near.isdisjoint(far)
            cases += 1
    print("grid widths and shifts tested", cases)


def scales():
    # Exact integer arithmetic for mu = 1/16 on a progression.
    rows = []
    for b in range(14, 23, 2):
        # Here n = 16 * 2^b, L = 2^b and log2 Z = L + b.
        n = 16 << b
        zlog = (1 << b) + b
        q = zlog // 2 - 8
        d, alog = 64, 12
        slog = (q.bit_length() - 1) // 2
        hlog = q + slog
        ulog = 2 * q - alog
        klog = ulog - hlog
        assert 1 << alog >= 64 * d
        assert 0 < klog and klog + ulog <= n - 1
        l = q // 4
        g = (q - 1).bit_length()
        p = isqrt(q) // g**2
        if p == 0:
            continue
        J = ((1 << hlog) + q - 1) // q
        m = p * J * ((q + l - 1) // l)
        assert (m << l) < (1 << ulog)
        assert p <= (1 << klog)
        assert ((g + 1) * p * g) << klog <= (4 << (q - alog))
        assert q <= zlog  # Q divides 32Z
        rows.append((n, q, g, p))
    assert rows and rows[-1][-1] > 1
    print("enabled large scales (n, q, g, p)", rows)


if __name__ == "__main__":
    row_differences()
    offsets_test()
    private_test()
    layouts()
    scales()
