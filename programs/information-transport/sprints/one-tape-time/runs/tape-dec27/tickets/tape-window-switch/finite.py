"""Small exhaustive cases of the arithmetic, short walks and catalogue counting."""
from itertools import combinations
from math import comb, prod
from random import Random


def moduli():
    total, worst = 0, 0
    for w, cap in [(3, 4), (4, 3), (5, 3), (6, 2)]:
        for x in range(1 << w):
            other = sorted(set(range(1 << w))-{x})
            for r in range(1, cap+1):
                limit = 4*(w*r+1)
                for pool in combinations(other, r):
                    value = prod(abs(x-y) for y in pool)
                    assert 1 <= value <= 1 << (w*r)
                    q = next(j for j in range(2, limit+1) if value % j)
                    assert all(x % q != y % q for y in pool)
                    worst = max(worst, q)
                    total += 1
    print("one-versus-pool checks, largest used nondivisor", total, worst)


def pairs(x, n, b, m):
    out = []
    for start in range(0, n, b):
        length = min(b, n-start)
        old = (x >> (n-start)) % m
        block = ((x >> (n-start-length)) & ((1 << length)-1)) << (b-length)
        out.append((old << b) | block)
    return out


def live_layers(words, n, b, m):
    return [set(layer) for layer in zip(*(pairs(y, n, b, m) for y in words))]


def seam():
    # The assembly can take its incoming block from a different prefix
    # when the old residue collides. Only the pair projections are tested.
    words = {0, 17}
    for m in (2, 3):
        layers = live_layers(words, 5, 3, m)
        possible = {x for x in range(32) if all(f in layer for f, layer in
                                                zip(pairs(x, 5, 3, m), layers))}
        assert possible == (words | {1, 16} if m == 2 else words)
        print("words passing both pair projections", m, sorted(possible))


def transform(z, x, k):
    # x masks the successive contiguous windows of z.
    return sum((((z >> j) & x).bit_count() % 2) << j for j in range(k))


def move(u, v, label, side):
    e = label & 1
    sign = 1 if label < 4 else -1
    if label & 2:
        return u, (v+sign*(2*u+e)) % side
    return (u+sign*(2*v+e)) % side, v


def moments():
    # tr(A^64)-8^64 bounds the 64th power of every nonconstant eigenvalue
    # of the unnormalized symmetric matrix. Integer arithmetic throughout.
    for side in (2, 4, 8):
        size = side*side
        edges = [[a*side+b for a, b in (move(*divmod(i, side), lab, side)
                                        for lab in range(8))] for i in range(size)]
        for i, neighbors in enumerate(edges):
            for lab, neighbor in enumerate(neighbors):
                assert edges[neighbor][lab ^ 4] == i
        trace = 0
        for i in range(size):
            row = [int(i == j) for j in range(size)]
            for _ in range(32):
                row = [sum(row[j] for j in adj) for adj in edges]
            trace += sum(t*t for t in row)
        assert 0 <= trace - 8**64 <= 50**32
    print("integer spectral checks", 4, 16, 64)


def isolation():
    w, k = 4, 8
    for delta in range(1, 1 << w):
        counts = [0]*(1 << k)
        for z in range(1 << (w+k-1)):
            counts[transform(z, delta, k)] += 1
        assert set(counts) == {1 << (w-1)}
    print("nonzero differences with exactly uniform outputs", (1 << w)-1)

    # Reduced widths, but k, the full pair universe and walk-length
    # bound have exactly the definitions in saturation.md.
    n, b, k = 12, 6, 8
    words = {0, 37, 1543, 4095}
    def injective(m):
        for shift in range(n):
            prefixes = {x >> shift for x in words}
            if len({x % m for x in prefixes}) < len(prefixes):
                return False
        return True
    modulus = next(m for m in range(2, (1 << (b-1))) if injective(m))
    layers = live_layers(words, n, b, modulus)
    w = 2*b
    m = (w+k)//2
    side = 1 << m
    t = 16*(w+n.bit_length()+1)
    todo = {(i, x) for i in range(len(layers)) for x in range(1 << w)}
    count = len(todo)
    # A fixed generator supplies one test walk only. No sampling at execution.
    draw = Random(51)
    u, v = draw.randrange(side), draw.randrange(side)
    first = None
    for j in range(t+1):
        z = u | (v << m)
        hit = [{y: transform(z, y, k) for y in A} for A in layers]
        todo = {(i, x) for i, x in todo
                if any(x != y and transform(z, x, k) == h for y, h in hit[i].items())}
        if j == 0:
            assert todo
        if not todo:
            first = j+1
            break
        u, v = move(u, v, draw.randrange(8), side)
    assert first is not None and first <= t+1
    print("walk prefix modulus, demands, vertices needed, budget", modulus, count, first, t+1)


def deletion():
    tested, forced = 0, 0
    for univ, m in [(6, 2), (5, 3), (5, 4)]:
        worlds = list(map(frozenset, combinations(range(univ), m)))
        for bits in range(1 << len(worlds)):
            family = [a for i, a in enumerate(worlds) if bits >> i & 1]
            marks = {}
            for A in family:
                for x in A:
                    marks[A-{x}] = marks.get(A-{x}, 0)+1
            bad = [A for A in family if any(marks[A-{x}] == 1 for x in A)]
            assert len(bad) <= comb(univ, m-1)
            tested += 1
            forced += int(len(family) > comb(univ, m-1))
    print("deletion classes, above forcing threshold", tested, forced)


if __name__ == "__main__":
    moduli()
    seam()
    moments()
    isolation()
    deletion()
