"""Factorial capacities and end-to-end checks. No external randomness."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, isqrt

from traversal import calls, control, design, evaluate, locate, move, path_rank, size, threshold
from encoding import relabel, unrank
from fidelity import certificate

path = control["path"]


def disagreement(p):
    return 2*p*(1-p)


def exhaustive():
    u, v = 2, size(2)
    assert v == 7 and design(u).steps == 1
    weights = Counter()
    for z, word in enumerate(permutations(range(1, v+1))):
        arcs = path(word)
        assert locate(v, arcs) == (u, z)
        pairs, j = calls(u, z)
        log = []

        def source(n, x):
            assert n == u
            log.append(x)
            return int(x == 1)

        bit = evaluate(v, arcs, source)
        if pairs:
            (x, y), = pairs
            assert log == [x, y]
            assert bit == int(j == 0 and (x == 1) != (y == 1))
            if x != y and j == 0:
                weights[tuple(sorted((x, y)))] += 1
        else:
            assert not log and bit == 0

    # The active nontrivial tests are undirected edges of the swap.
    swap = [(i, relabel(2, i, (1, 0))) for i in range(16)]
    assert set(weights) == {(x, y) for x, y in swap if x < y}
    count = Counter()
    errors = set()
    for mask in range(1 << 16):
        def changed(x, y):
            return ((mask >> x) ^ (mask >> y)) & 1

        ref = Q(sum(changed(x, y) for x, y in swap), 32)
        p = Q(sum(w*changed(x, y) for (x, y), w in weights.items()), factorial(v))
        out = disagreement(p)
        assert (out == 0) == (ref == 0) and p <= Q(1, 2)
        count[ref] += 1
        if ref:
            errors.add(out/ref-1)
    print(f"{factorial(v)} orders and {sum(count.values())} tables, {count[0]} invariant,"
          f" signed relative error [{min(errors)}, {max(errors)}]")


def invalid():
    def forbidden(*args):
        raise AssertionError(args)

    for v in range(25):
        word = tuple(range(1, v+1))
        if v not in {size(u) for u in range(2, 25)}:
            assert evaluate(v, path(word), forbidden) == 0
    for arcs in ([(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (7, 7)],
                 [(1, 2), (2, 3), (3, 4), (4, 5), (6, 7), (7, 6)],
                 [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (5, 7)],
                 [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8)],
                 [(1, 2), (2, 3)], path(range(1, 8)) + [(1, 1)]):
        assert evaluate(7, arcs, forbidden) == 0
    # All adjacency tables on three vertices, loops included.
    found = []
    for mask in range(512):
        arcs = [(i+1, j+1) for i, j in product(range(3), repeat=2)
                if (mask >> (3*i+j)) & 1]
        z = path_rank(3, arcs)
        if z is not None:
            found.append(z)
    assert sorted(found) == list(range(6))


def walks():
    for n in range(1, 17):
        for a in range(8):
            for i in range(n*n):
                assert move(n, move(n, i, a), a ^ 2) == i
    for m in range(1, 33):
        for h in range(m+1):
            b = m*m-isqrt(m**3 * max(0, m-2*h))
            for c in {m, (3*m)//2, 2*m-1}:
                a = sum(threshold(m, h, j, c) for j in range(2*m*m))
                assert a == min(b, c*h) and (a == 0) == (h == 0)
                assert h*m <= a <= c*h
    for u in range(2, 65):
        v, d = size(u), design(u)
        assert size(u-1) < v and factorial(v) == d.total
        assert d.width == factorial(v-2)
        assert d.block*d.steps <= d.total
        e = 1-(1-certificate(u))*d.width/d.side**2
        assert d.steps <= d.limit < 2*d.steps
        assert (1+e)*d.limit < 2*d.steps
        assert 1-Q(d.limit, 2*d.steps) <= e+Q(1, d.steps)
        assert design(u, 3).steps == 1
        if d.total % d.block:
            assert d.decode(d.total-1) is None
        assert d.decode(d.total-d.total % d.block-1) is not None
        assert d.decode(0)[0] == (0,)*d.steps
        assert d.decode((d.side**2-1)*2*d.steps**2)[0][0] == d.side**2-1
        if u > 15:
            continue
        for z in (0, d.total//5, d.block-1, d.total-1):
            arcs = path(tuple(i+1 for i in unrank(v, z)))
            assert locate(v, arcs) == (u, z)
            pairs, j = calls(u, z)
            for value in (lambda g: g.bit_count() % 2, lambda g: g & 1, lambda g: g == 1):
                log = []

                def answer(s, g):
                    assert s == u
                    log.append(g)
                    return value(g)

                bit = evaluate(v, arcs, answer)
                assert log == [g for pair in pairs for g in pair]
                assert all(a.bit_count() == b.bit_count() for a, b in pairs)
                h = sum(value(a) != value(b) for a, b in pairs)
                assert bit == (threshold(len(pairs), h, j, d.limit) if pairs else 0)
    print("All three-vertex inputs, invalid paths, thresholds through 32,"
          " torus inverses through 16, size and budget checks through 64")


if __name__ == "__main__":
    exhaustive()
    invalid()
    walks()
