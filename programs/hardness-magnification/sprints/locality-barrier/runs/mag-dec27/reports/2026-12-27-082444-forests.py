"""Finite checks for the small pieces and lookup argument, mag-dec27 hour 5."""
from itertools import product
from math import ceil, log2
from random import Random


def truth_tables(n, seed):
    rng = Random(seed)
    rows = list(range(1 << n))
    cols = [tuple((x >> j) & 1 for x in rows) for j in range(n)]
    for size in range(1, 19):
        for _ in range(16):
            pool = [rng.choice(cols) for _ in range(size)]
            while len(pool) > 1:
                a = pool.pop(rng.randrange(len(pool)))
                b = pool.pop(rng.randrange(len(pool)))
                i, j, v = (rng.getrandbits(1) for _ in range(3))
                pool.append(tuple(((x ^ i) & (y ^ j)) ^ v for x, y in zip(a, b)))
            yield size, pool[0]


def sensitivity():
    raw, holes = 5, 2
    z = 1 << raw
    cases = 0
    for leaves, table in truth_tables(raw + holes, 1341):
        for start in range(0, len(table), z):
            f = table[start:start+z]
            directed = sum(f[x] != f[x ^ (1 << j)]
                           for x in range(z) for j in range(raw))
            assert directed**2 <= 4 * leaves * sum(f) * (z - sum(f))
            cases += 1
    # A chain of binary XORs has too much sensitivity for the leaf bound.
    assert raw**2 > raw
    print("fixed-boundary formula tables", cases)


def thinning():
    n = 9
    pieces = [(0, 1, 2), (2, 3, 4), (4, 5, 6), (6, 7, 8)]
    tables = list(truth_tables(5, 901))
    tests = interactions = 0
    for offset in range(0, 144, 4):
        fs = [tables[offset+i][1] for i in range(4)]

        def out(i, x, a):
            return fs[i][8*a + sum(((x >> j) & 1) << b
                                    for b, j in enumerate(pieces[i]))]

        for center in range(1 << n):
            marked = set()
            for i, p in enumerate(pieces):
                for j in p:
                    if any(out(i, center, a) != out(i, center ^ (1 << j), a)
                           for a in range(4)):
                        marked.add(j)
            chosen = set()
            for j in range(n):
                if j not in marked and not any(j in p and chosen.intersection(p)
                                                for p in pieces):
                    chosen.add(j)
            for i, p in enumerate(pieces):
                for a in range(4):
                    goal = out(i, center, a)
                    for j in chosen.intersection(p):
                        assert out(i, center ^ (1 << j), a) == goal
                    both = set(p) - marked
                    if out(i, center ^ sum(1 << j for j in both), a) != goal:
                        interactions += 1
                    tests += 1
    assert interactions > 0
    print("overlap checks, failures without thinning", tests, interactions)


def lookup():
    # Two high fields, four rows each, two low output bits plus enable.
    count = 0
    for record in product(range(4), repeat=6):
        entries = [x + 4 for x in record] + [0, 0]
        for row in range(8):
            onehot = 1 << (row % 4)
            dictionary = [bool(onehot & mask) for mask in range(16)]
            answer = 0
            for bit in range(3):
                for high in range(2):
                    mask = sum(((entries[4*high+i] >> bit) & 1) << i
                               for i in range(4))
                    answer |= (int(dictionary[mask] and high == row//4) << bit)
            assert answer == entries[row]
            count += 1
    print("lookup entries", count)


def scale():
    # Binary logs of s. Only check the explicit table-storage ledger.
    for ell in [256, 512, 1024, 2048]:
        s = 1 << ell
        a = ell
        g = ell + ceil(log2(ell)) + 1
        r = 1 << ceil(3 * log2(ell))
        u = ell - ceil(6 * log2(ell))
        m = (s * (ell - ceil(20 * log2(ell))) // ell // r) * r
        charge = ((m//r + r) * a + ((r+u-1)//u) * (1 << u) + 1
                  + g * (m//r) * ((r+u-1)//u + 1))
        assert 0 < m <= s and charge < s
        print("log s, lookup fraction", ell, round(charge / s, 5))


if __name__ == "__main__":
    sensitivity()
    thinning()
    lookup()
    scale()
