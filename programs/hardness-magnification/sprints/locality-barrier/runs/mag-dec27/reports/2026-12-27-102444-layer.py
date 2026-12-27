"""Finite controls for the hour-seven raw readership arguments. Python 3."""
from collections import Counter
from itertools import combinations, product
from math import comb


def private():
    # Gate one reads two private bits. Gate two reads the other two and
    # the first answer, using arbitrary truth tables for both histories.
    total = skipped = 0
    for f, g, h in product(range(16), repeat=3):
        groups = Counter()
        live = [set(), set(), set()]
        for x in range(16):
            a = (f >> (x & 3)) & 1
            b = ((h if a else g) >> (x >> 2)) & 1
            groups[a, b] += 1
            for radius in (1, 2):
                if x.bit_count() <= radius:
                    live[radius].add((a, b))
        for radius in (1, 2):
            for use in combinations(range(2), radius):
                hits = miss = 0
                prev = 0
                gain = 1
                for j in range(2):
                    table = (h if prev else g) if j else f
                    zero = table & 1
                    copies = sum((table >> i) & 1 == zero for i in range(4))
                    if copies > 1:
                        miss += 1
                        prev = zero
                        gain *= copies
                    else:
                        flip = hits in use
                        hits += 1
                        prev = zero ^ flip
                        gain *= 3 if flip else 1
                    if j == 0:
                        first = prev
                assert (first, prev) in live[radius]
                assert groups[first, prev] == gain
                assert gain >= 2**miss * 3**sum(i < hits for i in use)
                total += 1
                skipped += miss
    print("private trajectories, skipped groups", total, skipped)


def check_graphs():
    def vertices(edges):
        return {v for edge in edges for v in edge}

    # Enumerate loopless multigraphs on four vertices, multiplicity up to
    # three. Test every inclusion-minimal excess by its connected prefixes.
    pairs = list(combinations(range(4), 2))
    checked = partial = 0
    for sizes in product(range(4), repeat=6):
        edges = [pair for i, pair in enumerate(pairs) for _ in range(sizes[i])]
        n = len(edges)
        if n <= len(vertices(edges)):
            continue
        # A minimal excess has at most five edges for four vertices.
        if n > 5 or any(j > len(vertices(sub)) for j in range(1, n)
                        for sub in combinations(edges, j)):
            continue
        deg = Counter(v for e in edges for v in e)
        assert n == len(deg) + 1 and 2 <= min(deg.values()) <= max(deg.values()) <= 4
        got = [edges.pop()]
        while edges:
            got.append(edges.pop(next(i for i, e in enumerate(edges)
                                      if vertices(got).intersection(e))))
            assert len(vertices(got)) <= len(got) + 1
            partial += 1
        checked += 1
    assert checked and partial
    # Merely edge-disjoint pieces can give unbounded raw fan-in at one reader.
    stars = [(0, i) for i in range(1, 10) for _ in range(3)]
    assert sum(0 in pair for pair in stars) == 27
    print("minimal excesses, connected extensions, common reader", checked, partial, 27)


def table_rows():
    # A history of i earlier bits occupies row 2^i plus its binary value.
    # Distinct i must give disjoint sets, including for all-zero histories.
    for v in range(1, 15):
        rows = [2**i + val for i in range(v) for val in range(2**i)]
        assert rows == list(range(1, 2**v))
    for n in (32, 64, 128, 256, 512, 1024):
        k = 2*n
        exact = comb(k, n)
        assert 4**n <= 4*n*exact
        for single in (True, False):
            available = exact if single else sum(comb(k, j) for j in range(k+1)
                                                if (j-n)**2 <= n)
            p = (n.bit_length()+1)//2 + 8 if single else 8
            v = k-p
            # Upper bound the binary length of the number of placements
            # times all padded local codes. No huge powers of two needed.
            bits = n*k + 4*v*k.bit_length() + 17*(2**v)
            assert bits < available
    print("sentinel sizes, single-layer and band inequalities", 14, 12)


if __name__ == "__main__":
    private()
    check_graphs()
    table_rows()
