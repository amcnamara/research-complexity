"""Finite incidence counts for the outer-family argument on tiny spaces."""

from itertools import combinations, product
from math import isqrt


def parity(x, y):
    return (x & y).bit_count() % 2


def space(rows):
    values = {0}
    for x in rows:
        values |= {x ^ y for y in values}
    return frozenset(values)


def all_spaces(n, k):
    answer = {}
    for rows in combinations(range(1, 2**n), k):
        s = space(rows)
        if len(s) == 2**k:
            answer.setdefault(s, rows)
    return answer


def image_size(rows, xs):
    return len({tuple(parity(r, x) for r in rows) for x in xs})


def pairs():
    # All row spaces of dimension three in five dimensions.
    # On a hyperplane of rank four, surplus one uses three rows.
    spaces = all_spaces(5, 3)
    hist = {}
    for a, b in product(spaces, repeat=2):
        size = len(a & b)-1
        assert size >= 1
        hist[size] = hist.get(size, 0)+1
    assert sum(hist.values()) == 155**2
    masks = {z: [x for x in range(32) if parity(x, z) == 0] for z in range(1, 32)}
    compared = deficient = dependent = renewed = 0
    for full, rows in spaces.items():
        for z, xs in masks.items():
            rank_test = image_size(rows, xs)
            assert (rank_test < 8) == (z in full)
            compared += 1
            if z in full:
                deficient += 1
                assert rank_test == 4
                assert image_size((rows[0], rows[1], rows[0] ^ rows[1]), xs) <= 4
                dependent += 1
                # Extra row on the same enabled span cannot erase this gap.
                for r in range(32):
                    assert image_size(rows+(r,), xs) <= 8
                    renewed += 1
    return hist, compared, deficient, dependent, renewed


def several():
    # Two 3-dimensional blocks, each contributing one missing direction.
    # Actual map from dimension six to four rows, postprocessed by its rows.
    comparisons = 0
    suffix = 0
    for dual, basis in all_spaces(6, 2).items():
        low = [v for v in range(1, 8) if all(not parity(v, x) for x in dual)]
        high = [v << 3 for v in range(1, 8) if all(not parity(v << 3, x) for x in dual)]
        assert low and high
        rows = [x for x in range(64) if all(not parity(x, v) for v in basis)]
        for h, j in product(low, high):
            xs = [x for x in range(64) if not parity(h, x) and not parity(j, x)]
            assert len(xs) == 16 and image_size(rows, xs) <= 4
            additions = (h & -h, j & -j)
            extension = {v ^ w for v in xs for w in space(additions)}
            assert len(extension) == 64
            assert image_size(rows, extension) == 4*image_size(rows, xs)
            comparisons += 1
            suffix += 2
    return comparisons, suffix


def boundary():
    # Three two-row lists in dimension four with pairwise disjoint nonzero spans.
    # They can all end in a basis. Strict majority then works for all hyperplanes.
    family = [(1, 2, 4, 8), (4, 8, 1, 2), (5, 10, 1, 2)]
    missed = covered = 0
    for z in range(1, 16):
        xs = [x for x in range(16) if not parity(x, z)]
        bad = sum(image_size(row[:2], xs) < 4 for row in family)
        assert all(image_size(row, range(16)) == 16 for row in family)
        assert bad <= 1
        missed += bad
        covered += bad == 0
    return missed, covered


def embeddings():
    # Smaller instance: three ordinary columns e1, e2, e1+e2 and one
    # zero. Mark e1. One zero and one nonzero enabled realizes both signs.
    # Attach an arbitrary top part and a 3-dimensional hyperplane.
    plus = minus = cases = 0
    for top in range(2):
        for z in range(1, 8):
            points = [x << 3 for x in range(1, 8) if parity(x, z) == 0]
            assert len(space(points[:2])) == 4
            for y in (2, 4, 6):
                for bits in product((0, 1), repeat=5):
                    cols = (1, points[0]+bits[0], points[1]+bits[1], bits[2],
                            bits[3], y+bits[4])
                    active = space(cols)
                    assert len(cols) == 6 and len(active) == 16
                    assert ((2+top) in active) == (y == 2)
                    restored = space(cols+((z & -z) << 3,))
                    assert len(restored) == 32 and ((2+top) in restored) == (y == 2)
                    plus += y == 2
                    minus += y != 2
                    cases += 1
    return cases, plus, minus


def scales():
    checks = 0
    for ell in (32, 41, 53, 66, 105, 201):
        for P in (2**ell, 2**ell+16, 2**(ell+1)-16):
            P0 = 16*((P//16)//256)
            M, M0 = 16*P, 16*P0
            s = isqrt(2*M)
            for g in {25, ell, max(25, ell//2)}:
                for k in {1, g, max(1, g//2), s, s//32}:
                    for lag in (0, k):
                        if not lag and k > g:
                            continue
                        b = 9 if lag else max(9, (k+2)//3)
                        g0 = g-b
                        assert 2**g0 <= P0 and g0 >= 16
                        d = P//(64*k)
                        K = M-M0-b-k*(d-1)-lag
                        free = 2*M-K-16*k*d-2*M0-b-lag*d
                        assert K+k*d+M0+2*g0 <= M+2*g
                        assert min(K, free) >= M-P and M+2*g-K <= P+3*g
                        for y, null in product((M0, M0+g0-1), (g0, 7*g0)):
                            w = K+k*(d-1)+b+y
                            rank = K+k*(d-1)+y-null
                            assert M <= w+lag < M+g
                            assert g <= w-rank <= 7*g and rank >= M-7*g-lag
                            assert w+lag-(rank+lag) == b+null
                            checks += 1
    return checks


if __name__ == "__main__":
    print("common normal histogram, restrictions, failures, dependent, extra", pairs())
    print("two losses, independent late increments", several())
    print("boundary failures, all-clean masks", boundary())
    print("lifts, positive, negative", embeddings())
    print("endpoint and rounding checks", scales())
