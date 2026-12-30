"""Finite local checks for parity.md, using fractions for all costs."""
from fractions import Fraction as Q
from itertools import product


def words(n):
    return list(product(range(2), repeat=n))


def capacities():
    total = 0
    for t, u, v in product(range(1, 13), repeat=3):
        for n in range(1, u*v+1):
            c = Q(8*t*n, 2**(t+u+v))
            if c >= Q(255, 256):
                assert max(t, u, v) <= 2 and n == u*v and c == 1
            total += 1
    assert Q(8, 2**(3+6)) > Q(2, 256)
    return total


def grouping():
    # One occupied label plus a second with the same pair parities.
    # For each label list the side it fixes and its two prescribed bits.
    tested = 0
    minimum = 4
    pairs = words(2)
    for x, y, flip, a, b in product(pairs, pairs, range(2), pairs, pairs):
        other = (tuple(v ^ flip for v in x), tuple(v ^ flip for v in y))
        for side, second in pairs:
            def pays(i, j):
                return all(w[s][(i, j)[s]] != q[(i, j)[s]]
                           for w, q, s in [((x, y), a, side), (other, b, second)])
            h = sum(pays(i, j) for i, j in pairs)
            for i, j in pairs:
                if not pays(i, j):
                    continue
                partner = 1-(i, j)[side]
                if (x, y)[side][partner] != a[partner]:
                    assert h >= 2
                    minimum = min(minimum, h)
                tested += 1
    return tested, minimum


def conditional():
    checked = 0
    for n in range(1, 8):
        cube = words(n)
        halves = [(i, v, {w for w in cube if w[i] == v})
                  for i in range(n) for v in range(2)]
        for i, v, A in halves:
            for j, w, B in halves:
                if A.isdisjoint(B):
                    assert (i, v) == (j, 1-w)
                    assert A | B == set(cube)
                    checked += 1
    return checked


def fused():
    # Four grouped assignments on two bits per side give 16 pattern
    # indicators per label. Fuse across labels with both possible flips.
    # Each selected pair at a label chooses the unique second assignment.
    n = 0
    for x, y, i, j, mask, e, label in product(
            words(2), words(2), range(2), range(2), words(2), range(2), range(2)):
        required = int((x[i], y[j]) == (mask[label], mask[label]^e))
        observed = 0
        for flip in range(2):
            a = x[i] ^ (flip * label)
            b = y[j] ^ (flip * label)
            observed += int((a^b) == e and mask == (a, a^flip))
        assert observed == required
        n += 1
    return n


def identity():
    n = 0
    for q, side in words(2):
        for cells in product(range(4), repeat=4):
            P = O = D = A = 0
            for (x, y), v in zip(words(2), cells):
                u, w = ((x, y), (y, x))[side]
                D += v*(u != q)
                A += v*(u-q)*w
                if u != q:
                    P += v*(u == w)
                    O += v*(u != w)
            assert P+O == D and P-O+(1-2*q)*D == 2*A
            n += 1
    return n


if __name__ == "__main__":
    print("capacities", capacities(), "compatible incidences and minimum", grouping())
    print("conditional pairs", conditional(), "two-label masks", fused())
    print("mixed cell identities", identity())
