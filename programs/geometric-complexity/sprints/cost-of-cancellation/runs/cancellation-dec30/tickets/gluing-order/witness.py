"""Check marginal conversion, all force patterns and an adverse source ambiguity."""

from itertools import product
from math import comb


def table(entries):
    result = [0] * 4
    for bit, other, weight in entries:
        result[2 * bit + other] += weight
    return tuple(result)


def read(dist, reverse=False):
    triples = [((w, v, u) if reverse else (u, v, w), mass)
               for (u, v, w), mass in dist.items()]
    return (table((u, v, mass) for (u, v, w), mass in triples),
            table((u ^ v, w, mass) for (u, v, w), mass in triples))


def couple(left):
    first, last = left
    dist = {}
    for s in range(2):
        p = first[2 * (1 ^ s) + 1]
        q = last[2 * s + 1]
        amount = sum(last[2*s:2*s+2])
        overlap = min(p, q)
        for (v, w), weight in zip(product(range(2), repeat=2),
                                  (amount - p - q + overlap, q - overlap,
                                   p - overlap, overlap), strict=True):
            assert weight >= 0
            dist[s ^ v, v, w] = weight
    assert read(dist) == left
    return dist


def projected(dist):
    return tuple(sum(mass * (u, v, w, u ^ v ^ w)[i]
                     for (u, v, w), mass in dist.items()) for i in range(4))


def check_grid(n):
    count = forced = fixed = 0
    for a in range(n+1):
        m = (a, n-a)
        choices = [range(x+1) for x in m]
        for p0, p1, q0, q1 in product(*choices, *choices):
            left = ((a-p0, p1, n-a-p1, p0), (a-q0, q0, n-a-q1, q1))
            dist = couple(left)
            right = read(dist, reverse=True)
            u, v, w, z = projected(dist)
            wr, vr, ur, zr = projected(couple(right))
            assert (u, v, w, z) == (ur, vr, wr, zr)
            r = sum(mass for (_, j, k), mass in dist.items() if j ^ k)
            lo = max(abs(v-w), abs(u-z))
            hi = n-max(abs(v+w-n), abs(u+z-n))
            assert lo == r <= hi
            if q0 in (0, a) and q1 in (0, n-a):
                assert hi == lo
                forced += 1
            if z in (0, n):
                assert read(couple(right), reverse=True) == left
                fixed += 1
            count += 1
    print(n, "units:", count, "flows,", forced, "forced columns,", fixed, "fixed rims")


def check_columns(m):
    matrices = set()
    slopes = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    for column in product(range(4), repeat=m):
        rows = tuple(tuple(slopes[c][j % 2] if j // 2 == i else 0
                           for j in range(2*m)) for i, c in enumerate(column))
        matrices.add(rows)
    assert len(matrices) == 4**m
    return len(matrices)


def check_moments():
    for k in (2, 3, 4):
        for m in (1, 2):
            counts = [0] * (m+1)
            for cols in product(product(range(4), repeat=m), repeat=k):
                r = sum(len(set(row)) > 1 for row in zip(*cols))
                counts[r] += 1
            assert counts == [4**m * comb(m, r) * (4**(k-1)-1)**r for r in range(m+1)]


if __name__ == "__main__":
    check_grid(12)
    aligned = {(0, 0, 0): 1, (1, 1, 1): 1}
    crossed = {(0, 0, 1): 1, (1, 1, 0): 1}
    assert read(aligned) == read(crossed)
    assert read(aligned, True) != read(crossed, True)
    print("distinct slope arrays:", [check_columns(m) for m in range(1, 7)])
    check_moments()
    print("collision multiplicities for 1 and 2 rims through order 4 passed")
