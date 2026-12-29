"""Exact rank subwords on a triangle, and two local controls."""
from collections import Counter
from itertools import product

counts = Counter()


def bits(x):
    return [i for i in range(x.bit_length()) if x >> i & 1]


def parity(x):
    return x.bit_count() & 1


def span(vectors):
    out = {0}
    for a in vectors:
        out |= {v ^ a for v in out}
    return out


def dimension(points):
    z = next(iter(points))
    return len(span(p ^ z for p in points)).bit_length() - 1


def live_subwords(x):
    return [v for v in range(1, x+1) if v & x == v]


def flip(row, shift):
    return sum(1 << (v ^ shift) for v in bits(row))


def equations(u, v):
    # Exterior groups have 2 bits each, followed by two active bits and RHS.
    # Edges: 0 to 4, 1 to 2, 3 to 5.
    base = [17, 6, 40]
    for row, off in ((u, 0), (v, 2)):
        for m in range(1, 4):
            vals = {parity(p & m) for p in bits(row)}
            if len(vals) == 1:
                base.append(m << off | vals.pop() << 6)
    surviving = {x >> 4 for x in span(base) if not x & 15}
    # Independent RREF definition: row with its own pivot and no other pivots.
    cols = {min(bits(x)) for x in surviving if x}
    mask = sum(1 << j for j in cols)
    rows = [next(x for x in surviving if x & mask == 1 << j)
            if j in cols else 0 for j in range(3)]
    return tuple((row >> j) & 1 for row in rows for j in range(3))


def pair_supported(row, diff):
    return any((row >> (v ^ diff)) & 1 for v in bits(row))


def triangle():
    live = range(1, 16)
    dims = {r: dimension(bits(r)) for r in live}
    data = {(u,v): equations(u,v) for u,v in product(live, repeat=2)}
    support = {}
    for u, v in product(live, repeat=2):
        flags = [set() for _ in range(5)]
        for a, b in product(live_subwords(u), live_subwords(v)):
            h = dims[a]+dims[b]
            flags[h].update(enumerate(data[a,b]))
            counts["witnesses"] += 1
        assert flags[dims[u]+dims[v]] == set(enumerate(data[u,v]))
        assert (0, 0) not in flags[0]
        assert ((0, 0) in flags[1]) == pair_supported(u, 1)
        for h, table in enumerate(flags):
            assert bool(table) == (h <= dims[u]+dims[v])  # these tiny lists only
            support[u,v,h] = table
            counts["tables"] += 1
        for h in range(5):
            # Extending a list cannot erase a supported sign, including
            # when the matched hull dimension changes.
            for small in live_subwords(u):
                if (small,v,h) in support:
                    assert support[small,v,h] <= flags[h]
    for (u,v,h), table in support.items():
        for a,b in product(range(4), repeat=2):
            moved = support[flip(u,a),flip(v,b),h]
            assert {p for p in table if p[0] % 3 != 2} == {
                p for p in moved if p[0] % 3 != 2}
            counts["translations"] += 1
        for k in bits(u):
            smaller = u ^ (1 << k)
            if not smaller:
                continue
            after = support[smaller,v,h]
            assert after <= table
            counts["deletions"] += 1
            if (0,0) in table:
                counts["kept" if (0,0) in after else "lost"] += 1
    # E >= 2 on both inputs. The observed bit is permission for tuple 01.
    # A fallback pair at 10,11 protects the supported sign in the second case.
    for row, result in ((3,(1,0)), (15,(1,1)), (10,(0,0))):
        got = tuple(int((0,0) in support[m,15,1]) for m in (row, row ^ 2))
        assert got == result
        print("tuple masks / supported missing pivot", row, row ^ 2, got)
    small = [0, 6, 5, 7]
    large = small + [4]
    assert dimension(small) == dimension(large) == 3
    assert not pair_supported(sum(1 << t for t in small), 4)
    assert pair_supported(sum(1 << t for t in large), 4)


def skipped():
    # Latent a in {0,...,4}, b in {0,1}. Local tuples below include
    # a three-bit fanout source, four membership gates and four products.
    # Equality trees only repeat a carried bit.
    traces, boundary = [], []
    for a, b in product(range(5), range(2)):
        vector = [int(a in (0, i)) for i in range(1, 5)]
        row = vector + [b] + [x*b for x in vector]
        boundary.append(sum(x << i for i, x in enumerate(row)))
        traces.append([a,b] + [a | (x << 3) for x in vector]
                      + [x | (b << 1) | (x*b << 2) for x in vector] + row)
    assert dimension(boundary) == 9
    smallest = min(min(Counter(col).values()) for col in zip(*traces))
    assert smallest == 2
    assert max(dimension([v for v, x in zip(boundary,col) if x != t])
               for col in zip(*traces) for t in set(col)) == 7
    # All live subwords use some nonempty subset of these assignments.
    # No proper one can retain nine assignments. Regardless of which
    # smaller subsets can be realized, dimension eight is missing.
    print("full dimension / smallest multiplicity / largest proper rank", 9, smallest, 7)


if __name__ == "__main__":
    triangle()
    skipped()
    print(dict(counts))
