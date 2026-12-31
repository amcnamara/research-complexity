"""Exact controls for the finite witness argument in grid.md. No third-party modules."""

from itertools import combinations, product


def column(t, factor=1):
    return tuple(factor * t**i for i in range(4))


def witnesses(i, scale):
    a, b = column(2*i+1), column(2*i+2, scale+i)
    return a, b, tuple(x-y for x, y in zip(a, b))


def rank(columns):
    # Fraction-free elimination in four dimensions.
    pivots = {}
    for v in columns:
        for j in range(4):
            x = v[j]
            if not x:
                continue
            if j not in pivots:
                pivots[j] = v
                break
            w = pivots[j]
            v = tuple(w[j]*a-x*b for a, b in zip(v, w))
    return len(pivots)


def affected(tiles, basis):
    k = len(basis)
    return [sum(rank((*basis, v)) == k for v in t) for t in tiles]


def check_grid():
    # Four row strips, two tiles of width two per strip. Each input to
    # a tile is (y,z), and its local labels are y, z, and y+z.
    tiles = [witnesses(i, 101) for i in range(8)]
    for i in range(0, 8, 2):
        assert rank(tiles[i][:2] + tiles[i+1][:2]) == 4
    checks = 0
    for group in combinations(tiles, 4):
        for reps in product(*group):
            assert rank(reps) == 4
            checks += 1

    # A nonzero query scalar does not alter any residual line. A zero
    # scalar needs no labels. All base-256 grid coordinates give one of
    # 16 live-strip patterns. Test the all-live maximum over all of them.
    flat = sum(tiles, ())
    maxima = []
    counts = []
    for k in range(4):
        most = n = 0
        for basis in combinations(flat, k):
            if rank(basis) < k:
                continue
            n += 1
            hits = affected(tiles, basis)
            assert all(h in (0, 1, 3) for h in hits)
            assert sum(h > 0 for h in hits) <= k
            # Zero, one or two saved if no witness, one or the whole
            # image is killed. Redecoding may use the sum reading.
            most = max(most, sum(min(h, 2) for h in hits))
        counts.append(n)
        maxima.append(most)
    assert maxima == list(range(4))
    assert affected(tiles, (tiles[0][2],)) == [1] + [0]*7
    # Without independent changes across strips, one line helps four tiles.
    repeated = tiles[:2]*4
    assert sum(h > 0 for h in affected(repeated, (tiles[0][2],))) == 4
    print("independent transversals", checks, "bases", counts, "max savings", maxima)


def check_sizes():
    # u just below, at and just above a perfect power. Check digit counts
    # independently of the asymptotic bound on the local number of probes.
    cases = 0
    for r, b0, shift in product((5, 9, 19), (3, 16, 127, 2**49), (-1, 0, 1)):
        u = b0**r + shift
        b = b0 + (shift > 0)
        assert (b-1)**r < u <= b**r
        side = (u+b-1)//b
        assert side**2*b**3 <= u**3
        for a in (0, 1, b**4-1, b**4, u**4-1):
            digits = [a // b**(4*j) % b**4 for j in range(r)]
            assert sum(x*b**(4*j) for j, x in enumerate(digits)) == a
        cases += 1
    print("rounding and storage", cases)


if __name__ == "__main__":
    check_grid()
    check_sizes()
