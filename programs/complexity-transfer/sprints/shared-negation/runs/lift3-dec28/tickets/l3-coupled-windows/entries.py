"""Small quotient with two optional slopes, two rank pins and parallel edges."""
from itertools import combinations, product
from collections import Counter
from rails import parity, constraints, project, support

# Coordinates here are physical edge indices. Duplicate them only when
# feeding the independent projection code, once on each side of the edge.
Q = [(0, 1), (1, 2), (2, 3), (3, 0)]
B = [(0, 2), (1, 3)]
A = [(0, 1), (2, 3)]
edges = Q+B+A
V = range(4)
inc = [[i for i, e in enumerate(edges) if u in e] for u in V]
masks = [sum(1 << i for i in row) for row in inc]
addr = range(1 << len(edges))
presets = [[z for z in addr if z & mask == z] for mask in masks]
count = Counter()


def word(beta, r, switches=(), negative=True):
    pins = [0] * 4
    for i in range(r):
        pins[A[i][0]] |= 1 << (6 + i)
    for u in switches:
        pins[u] |= 1 << u  # first endpoint of a cycle edge
    return [frozenset(z for z in presets[u] if not (z & pins[u]) and
                      parity(z & beta) == (negative and u == 0)) for u in V]


def rank(points):
    size = len(points)
    assert size and size & (size-1) == 0
    return size.bit_length()-1


def available(row, mask):
    return {parity(z & mask) for z in row}


def total(rows, mask):
    bits = {0}
    for row in rows:
        bits = {a ^ b for a in bits for b in available(row, mask)}
    return bits


def pairs(rows):
    bits = {0}
    for i, (u, v) in enumerate(B):
        pair = {parity((a ^ b) & 15) for a in rows[u] for b in rows[v]
                if not (a ^ b) & (1 << (4+i))}
        bits = {a ^ b for a in bits for b in pair}
    return bits


def outside_words(rows, ext):
    return [z for z in addr if all(z & masks[u] in rows[u] for u in ext)]


def pin(rows, u, i, b):
    rows[u] = frozenset(z for z in rows[u] if z >> i & 1 == b)
    assert rows[u]


def reduce_to(rows, ext, h, points):
    for u in ext:
        for i in inc[u]:
            if sum(rank(rows[w]) for w in ext) == h:
                return
            pin(rows, u, i, points[u] >> i & 1)
    assert h == 0


def projection(rows, ext):
    n = 2 * len(edges)
    keep, drop, local = [], [], []
    for u in V:
        coords = [2*i + edges[i].index(u) for i in inc[u]]
        if u in ext:
            drop.extend(coords)
            pts = [sum(1 << k for k in coords if z >> (k//2) & 1) for z in rows[u]]
            local.extend(constraints(pts, coords, n))
        else:
            keep.extend(coords)
    keep.sort()
    mat = project([3 << (2*i) for i in range(n//2)], drop, keep, n, local, True)
    return dict(zip(keep, mat))


def direct(y, ext, beta, r):
    high = sum(rank(y[u]) for u in ext)
    realizations = outside_words(y, ext)
    assert realizations
    for i, e in enumerate(edges):
        if sum(u in ext for u in e) != 1:
            continue
        u = next(u for u in e if u in ext)
        b = 2*i + 1 - e.index(u)
        flags = available(y[u], 1 << i)
        assert flags == ({0} if 6 <= i < 6+r and u == e[0] else {0, 1})
        for value in flags:
            z = next(z for z in realizations if z >> i & 1 == value)
            for h in range(high):
                w = y.copy()
                pin(w, u, i, value)
                reduce_to(w, ext, h, [z] * 4)
                assert projection(w, ext)[b] == (1 << b) | (value << 16)
                count["rhs"] += 1
    for i, (u, v) in enumerate(edges):
        if u not in ext or v not in ext:
            continue
        for h in range(high - 1):
            w = y.copy()
            pin(w, u, i, 0)
            pin(w, v, i, 1)
            reduce_to(w, ext, h, [min(row) for row in w])
            assert not outside_words(w, ext)
            count["inconsistent"] += 1
    # A path translation using only cycle edges embeds all exterior
    # restrictions of the even positive into the odd negative.
    dz = next(z for z in range(16)
              if all(parity(z & masks[u]) == (u == 0) for u in ext))
    for bits in range(1, 16):
        x = word(beta, r, support(bits), False)
        translated = x.copy()
        for u in ext:
            translated[u] = frozenset(p ^ (dz & masks[u]) for p in x[u])
            assert translated[u] <= y[u]
        mat = projection(x, ext)
        other = projection(translated, ext)
        assert all((mat[j] ^ other[j]) & 65535 == 0 for j in mat)
        count["translations"] += 1


def main():
    for opt, r in product(range(4), range(3)):
        beta = 15 | (opt << 4)
        y = word(beta, r)
        assert sum(map(rank, y)) == 12-r
        assert all(available(y[u], 1 << i) & available(y[v], 1 << i)
                   for i, (u, v) in enumerate(edges))
        for mask in addr:
            assert total(y, mask) == ({1} if mask == beta else {0} if mask == 0 else {0, 1})
            count["profiles"] += 1
        assert pairs(y) == {1}
        count["pairRejects"] += 1
        for bits in range(1, 15):
            direct(y, support(bits), beta, r)
    # Every coherent singleton word passes. The operations are increasing.
    for z in addr:
        assert 0 in pairs([{z & m} for m in masks])
        count["pairAccepts"] += 1
    print(dict(count))


if __name__ == "__main__":
    main()
