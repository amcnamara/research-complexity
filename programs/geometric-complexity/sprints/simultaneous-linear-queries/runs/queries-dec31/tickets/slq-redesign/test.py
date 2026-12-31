"""Exact finite checks for the masked change and the two leading stages."""
from fractions import Fraction as F
from itertools import product
from math import comb


def stage(t):
    d = (t.bit_length() - 1) // 2
    while comb(2 * d, d) < 2 * t:
        d += 1
    assert comb(2 * d - 2, d - 1) < 2 * t
    m = (81 * d + 9) // 10
    length = m + 2 * d
    rows = (1 << m) - (2 * length + 2)
    cols = comb(length, 2 * d) << m
    assert 0 < rows and 2 * length + 2 < t and cols <= 1 << (2 * length)
    assert t * rows * (1 << length) < 1 << (22 * d)
    term = cols << m
    count = term
    for i in range(m, length):
        term, rem = divmod(4 * (length - i) * term, i + 1)
        assert not rem
        count += term
    assert rows * cols <= count <= 162 * rows * cols
    return 22 * d, rows, cols, count


def dimensions(bits):
    # Model u=2**(t0//4) without constructing u.
    t0 = 1 << bits
    t1, r1, j1, n1 = stage(t0)
    t2, r2, j2, n2 = stage(t1)
    assert t2 < 2**16
    rows, cols, paths = r1 * r2, j1 * j2, n1 * n2
    logu = t0 // 4
    g = logu // (t2 + 1)
    assert 1 <= g and g * (t2 + 1) <= logu
    assert rows <= cols and logu**4 <= cols <= logu**8
    assert max((g * rows).bit_length(), cols.bit_length()) <= logu
    # Ceilings inflate the slot count by at most four.
    assert 16 * paths < g * rows * cols
    print("log2(t0)", bits, "leading stage output lengths", t1, t2,
          "column bits", cols.bit_length())


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def mix(basis, coeff):
    assert len(basis) == len(coeff)
    return tuple(dot(row, coeff) for row in zip(*basis))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def rank(vectors):
    pivots = {}
    for v in vectors:
        for i, b in pivots.items():
            if v[i]:
                v = sub(v, tuple(v[i] * x for x in b))
        for i, x in enumerate(v):
            if x:
                pivots[i] = tuple(F(y, x) for y in v)
                break
    return len(pivots)


def overlap(cols):
    return sum(F(dot(x, y) ** 2, dot(x, x) * dot(y, y))
               for i, x in enumerate(cols) for j, y in enumerate(cols) if i != j)


def mask_test():
    # Eight row positions, four equally frequent alternatives, eight outputs.
    u = 8
    D = u * u
    assert u * 4 * (2 * u) == u**3
    scale = 10**6
    decoded = {}
    for i in range(u):
        for a in range(4):
            # Each mask is dense. Its pivot is in the following row.
            aux = [tuple(1 + (i + 1) * (a + 1) * (x == (i + 1) % u * u + j)
                         for x in range(D)) for j in range(u)]
            coeff = [tuple((i + 2 + a + j) ** p for p in range(u))
                     for j in range(u)]
            masked = [tuple(scale * v + (a + 1) * (x == i * u + j)
                            for x, v in enumerate(mix(aux, c)))
                      for j, c in enumerate(coeff)]
            raw = masked + [tuple(scale * v for v in col) for col in aux]
            assert all(all(x != 0 for x in col) for col in raw)
            assert rank(raw) == 2 * u
            for j, c in enumerate(coeff):
                unit = tuple(F(x, a + 1) for x in sub(raw[j], mix(raw[u:], c)))
                assert unit == tuple(int(x == i * u + j) for x in range(D))
                decoded[i, a, j] = unit
            # Elementary successive differences, retaining the initial column.
            diffs = raw[:1] + [sub(x, y) for x, y in zip(raw[1:], raw)]
            assert rank(diffs) == 2 * u
            assert overlap(diffs) > u
            if i == a == 0:
                # Rebalancing test. Kill the *complete* active mask subspace.
                # On this block use a quotient with kernel exactly span(aux).
                proj = [tuple(int(x == j) for x in range(D)) for j in range(u)]
                assert overlap(proj) == 0
                assert rank(proj + aux) == 2 * u
                assert all(rank(aux + [sub(raw[j], proj[j])]) == u for j in range(u))
    for query in ([0] * u, [u**4 - 1] * u, list(range(u)),
                  [(i**5 * 37 + i) % u**4 for i in range(u)]):
        for j in range(u):
            y = mix([decoded[i, query[i] % 4, j] for i in range(u)], query)
            assert y == tuple(query[x // u] * (x % u == j) for x in range(D))
    print("512 dense readings, 128 per list, 256 restored units, 32 full-rank difference tests")


def basis_test():
    # Consecutive prefixes give overlapping supports for the changes.
    n = 16
    cols = [tuple(int(i == j) + int(j < i) for j in range(n)) for i in range(n)]
    new = cols[:1] + [sub(x, y) for x, y in zip(cols[1:], cols)]
    assert rank(new) == n and overlap(new) == 0
    # A shear on disjoint pairs, with condition unbounded as the slope grows.
    shear = [v if i % 2 == 0 else mix([new[i - 1], v], [10, 1])
             for i, v in enumerate(new)]
    assert rank(shear) == n and overlap(shear) == F(n * 100, 101)
    print("31 nonzeros yield an orthobasis, ordered overlap after shear", overlap(shear))


def prefix_test():
    # Eight vertices, two colors, two matchings, one marked chord owned per vertex.
    n = 8
    chords = [(i, i + 4, i) for i in range(4)]
    chords += [((j - 3) % 4, j, j) for j in range(4, 8)]
    # Entries 0..7 are anchors, 8..15 carry anchors, 16..23 tags.
    def unit(i):
        return tuple(int(i == j) for j in range(64))

    def mask(i, c):
        return tuple(7 * (2 * i + c + 1) + x for x in unit(24 + 2 * i + c))

    def add(a, b):
        return tuple(x + y for x, y in zip(a, b))

    def tagged(i, j, a):
        return add(unit(i), tuple(a * x for x in unit(16 + j)))

    def shrink(v):
        return tuple(F(x, 4096) if 16 <= j < 24 else x for j, x in enumerate(v))

    seen = set()
    for colors in product(range(2), repeat=n):
        m = [mask(i, c) for i, c in enumerate(colors)]
        p = [unit(-1)] + [sub(m[i], m[i + 1]) for i in range(n - 1)]
        for length in (1, 2, 4):
            p = [add(x, p[i - length]) if i >= length else x for i, x in enumerate(p)]
        assert p == [sub(m[0], v) for v in m]
        residuals = []
        carries = []
        for i, j, v in chords:
            raw = add(sub(m[i], m[j]), tagged(v, v, colors[v]))
            y = sub(raw, sub(p[j], p[i]))
            assert y == tagged(v, v, colors[v])
            seen.add(y)
            residuals.append(y)
            carries.append(tagged(v + n, v, 2 * (2 * colors[v] - 1)))
        tags = [unit(16 + j) for j in range(n)]
        changed = residuals + carries + tags
        assert rank(changed) == 24
        if sum(colors) in (0, n):
            assert overlap(changed) >= 8
            assert overlap([shrink(x) for x in changed]) < F(1, 10000)
    assert len(seen) == 16
    print("256 colorings, 2048 overlapping path tests, 16 terminal chord variants")


if __name__ == "__main__":
    dimensions(4096)
    dimensions(8192)
    mask_test()
    basis_test()
    prefix_test()
