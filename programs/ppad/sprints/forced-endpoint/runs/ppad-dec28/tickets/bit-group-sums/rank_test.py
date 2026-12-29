"""Exact finite controls for the matrix, sparse combinations and random basis."""
from collections import Counter
from itertools import combinations, product
from random import Random

from recode import bank, balanced, bits, bitonic, odd_even, order, reference, encode


def dot(a, b):
    return (a & b).bit_count() & 1


def pack(vector):
    return sum(v << i for i, v in enumerate(vector))


def xor_rows(rows, subset):
    value = 0
    while subset:
        bit = subset & -subset
        value ^= rows[bit.bit_length()-1]
        subset ^= bit
    return value


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            i = v.bit_length()
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)


def action(rows, x):
    return pack(dot(row, x) for row in rows)


def projection(rows, size, coordinates):
    counts = Counter()
    for x in range(1 << size):
        both = x + (action(rows, x) << size)
        counts[tuple((both >> j) & 1 for j in coordinates)] += 1
    return counts


def low_weight(n, k):
    for i in range(1, k+1):
        for positions in combinations(range(n), i):
            yield sum(1 << j for j in positions)


def basis_controls():
    # A short linear relation involving the public choice bits is the
    # entire failure condition for exact independence on one pair.
    rows = [0b001111, 0b110011, 0b111100]
    for k in (1, 2, 3):
        defects = sum(len(projection(rows, 6, locs)) != (1 << k)
                      for locs in combinations(range(9), k))
        distance = min(x.bit_count()+xor_rows(rows, x).bit_count()
                       for x in range(1, 1 << len(rows)))
        assert bool(defects) == (k >= distance)
        print("project", k, defects, "distance", distance)
    # One controller choosing another column as a function of data is
    # not itself an affine map on the independent pair choices.
    equal = sum(dot(3, x) == 0 for x in range(4))
    assert equal == 2
    selectors = [0, 1]
    assert all(sum(dot(3, x) == v for x in range(4)) == equal for v in selectors)
    assert all(any(dot(3, x) == v for v in selectors) for x in range(4))
    # Count every invertible four-by-four map. The upstream rows are
    # fixed before the output basis is chosen.
    d = [1, 2, 4, 8]
    stat = Counter()
    for u in product(range(1, 16), repeat=4):
        if rank(u) != 4:
            continue
        y = [xor_rows(d, a) for a in u]
        assert rank(y) == 4
        short = [z for z in low_weight(4, 2) if xor_rows(y, z).bit_count() <= 1]
        stat[rank(short)] += 1
    assert sum(stat.values()) == 20160 and stat[0] and stat[4]
    print("invertible", sorted(stat.items()))


def trace_controls(schedule):
    t = bank(16, schedule)
    perm = order(t)
    rng = Random(604)
    z = balanced(4, rng)
    p, b, offset = 16, 4, t.n+16

    def fields(data, names):
        row = reference(t, names, bits(data, p))
        return pack(encode(t, perm, row)[offset:-p])

    zero = fields(0, z)
    deltas = [fields(1 << i, z)^zero for i in range(p)]
    assert rank(deltas) == p
    # In every observed table column the first p positions carry
    # a full-rank encoding, including the long rows.
    assert rank([x & ((1 << p)-1) for x in deltas]) == p
    rows = [pack((delta >> j) & 1 for delta in deltas) for j in range(p)]
    assert min(x.bit_count() for x in rows) >= p//2
    assert all(all(row & (15 << (g*b)) for g in range(b)) for row in rows)
    # A collection of short combinations with much smaller movement.
    short = [u for u in low_weight(p, 2) if xor_rows(rows, u).bit_count() <= 1]
    assert rank(short) >= p-2
    # Paired changes to both permutations and the entire table in one
    # group. Check the XOR law for all subsets for each sample pair.
    for _ in range(24):
        x1, x2 = rng.randrange(1 << p), rng.randrange(1 << p)
        z2 = z.copy()
        for g in range(b):
            for h in (0, p//2):
                a, c = [i for i in range(h, h+p//2) if z[i]//b == g]
                if rng.randrange(2):
                    z2[a], z2[c] = z2[c], z2[a]

        def value(choices):
            take = lambda g: (choices >> g) & 1
            select = sum(15 << (g*b) for g in range(b) if take(g))
            data = x1 ^ ((x1 ^ x2) & select)
            names = [other if take(base//b) else base for base, other in zip(z, z2)]
            return fields(data, names)

        anchor = value(0)
        columns = [value(1 << i)^anchor for i in range(b)]
        for mask in range(1 << b):
            assert value(mask) == anchor ^ xor_rows(columns, mask)
    print(schedule.__name__, "table rank", rank(deltas), "short rank", rank(short),
          "group choices", 24*16)


def interleaving():
    # Try arbitrary changes on the allowed groups, then find selected
    # columns whose unmodified projection gives a rank witness.
    rng = Random(570)
    b, tests = 32, 0
    p = b*b
    masks = [sum(1 << (i*b+g) for i in range(b)) for g in range(b)]
    for s in (1, 2, 4, 8):
        stops = list(range(p//2+4*s, p+1, 4*s))
        for _ in range(40):
            support = [set(rng.sample(range(b), s)) for _ in stops]
            raw = [(1 << t)-1 for t in stops]
            edited = [row ^ (rng.getrandbits(p) & sum(masks[g] for g in groups))
                      for row, groups in zip(raw, support)]
            witnesses = []
            for _ in range(64):
                keep = {g for g in range(b) if rng.randrange(4*s) == 0}
                block = [(j, next((v for v in range(t-4*s, t) if v % b in keep), None))
                         for j, t in enumerate(stops) if support[j].isdisjoint(keep)]
                indices = [(j, i) for j, i in block if i is not None]
                cols = sum(1 << i for _, i in indices)
                assert all(edited[j] & cols == raw[j] & cols for j, _ in indices)
                witnesses.append(len(indices))
                assert rank([edited[j] & cols for j, _ in indices]) == len(indices)
            assert max(witnesses) >= len(stops)*3/8
            tests += 1
    print("interleaved", tests, "arbitrary edits", tests*64, "restrictions")


if __name__ == "__main__":
    basis_controls()
    for route in (bitonic, odd_even):
        trace_controls(route)
    interleaving()
