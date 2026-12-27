"""Geometry, projected truth tables and finite cost checks for grid.md."""
from itertools import product
from math import comb

from branching import masks


def horizontal(r, L):
    step = 2*(L+1)
    return [[(row+i, col) for i in range(L+2)]
            for row in range(0, r-step+1, step) for col in range(r)]


def mixed(r, L):
    step = 4*(L+1)
    for row, col in product(range(0, r-step+1, step), repeat=2):
        for x in range(L+1):
            turn = row+3*L-x
            yield ([(i, col+x) for i in range(row, turn+1)]
                   + [(turn, j) for j in range(col+x+1, col+3*L+1)])


def check(paths, r, L, axes):
    all_sites = [v for p in paths for v in p]
    assert len(all_sites) == len(set(all_sites))
    assert all(0 <= i < r and 0 <= j < r for i, j in all_sites)
    assert all(len(p) >= 3 and all(abs(i-u)+abs(j-v) == 1
                                   for (i, j), (u, v) in zip(p, p[1:]))
               for p in paths)
    for axis in axes:
        left = {p[0][axis] for p in paths}
        right = {p[-1][axis] for p in paths}
        assert all(abs(x-y) > L for x, y in product(left, right))


def geometry():
    total = occupied = 0
    for L in range(1, 9):
        for r in range(2, 66):
            hp = horizontal(r, L)
            assert len(hp) == r*(r//(2*(L+1)))
            mp = list(mixed(r, L))
            assert len(mp) == (L+1)*(r//(4*(L+1)))**2
            check(hp, r, L, [0])
            check([[(j, i) for i, j in p] for p in hp], r, L, [1])
            check(mp, r, L, [0, 1])
            total += 3
            occupied += 2*bool(hp)+bool(mp)
    print("geometry: layouts, nonempty:", total, occupied)


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            key = x.bit_length()
            if key not in pivots:
                pivots[key] = x
                break
            x ^= pivots[key]
    return len(pivots)


def path():
    # Three-by-three grid. Path 0-3-6-7-8 separates both directions at L=1.
    # The three independent seams are sites 3,6,7. Pins and unused tables
    # each have a unique optional entry. Index all terminal pairs at once.
    check([[(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]], 3, 1, [0, 1])
    words = list(product(range(3), repeat=2))
    q, k, h = 9, 4, 5
    full = (1 << 9)-1
    independent, _, _ = masks(words, 3, 3, 2, h)
    tied, _, _ = masks(words, 3, 1, 2, h)
    adjusted, _, _ = masks(words, 3, 1, 2, h+2)
    identity = sum(1 << (q*i+i) for i in range(q))
    error1, error2 = 1 << 1, 1 << 2
    # Two extra monomials have degree 9+h. Both vanish under the cap.
    # First table demands six entries in the first and seven in the second.
    first = (1 << 6)-1
    seventh = 1 << 6
    second = first | seventh
    assert first.bit_count() > k and second.bit_count() > k
    assert first.bit_count()+2+6 == second.bit_count()+2+5 == 9+h

    def evaluate(a, b, c, keep):
        # Mask every table independently before reading the output.
        x = a if keep >> 3 & 1 else 0
        y = b if keep >> 6 & 1 else 0
        z = c if keep >> 7 & 1 else 0
        result = 0
        if keep == full:
            result = sum(1 << (q*i+i) for i in range(q) if (x & y & z) >> i & 1)
            if x & first == first and y & z & seventh:
                result ^= error1
        # The second perturbation omits the unused table 4.
        if (keep | (1 << 4)) == full and x & second == second and y & z & seventh:
            result ^= error2
        return result

    def project(settings, same, blank):
        result = 0
        for s in settings:
            xyz = (s, s, s) if same else tuple((s >> (i*q)) & full for i in range(3))
            for keep in (range(1 << 9) if blank else [full]):
                result ^= evaluate(*xyz, keep)
        return result

    got = project(independent, False, True)
    assert got == identity
    assert rank([(got >> (q*i)) & full for i in range(q)]) == q
    assert project(independent, False, False) == identity ^ error2
    assert project(tied, True, True) == identity ^ error1
    assert project(adjusted, True, True) == identity
    print("rank, independent settings, tied and adjusted:", q, len(independent),
          len(tied), len(adjusted))
    print("omitting blanks and tying at unchanged excess each leaves an error")


def counting():
    cases = 0
    for p, b, q in product([1, 5, 17, 51], [1, 2, 3], [3, 7, 27, 41]):
        if b**b > q:
            continue
        n = next(i for i in range(1, q+1) if i**b >= q)
        N = p*b*q
        U = 1+sum(comb(n, j)*2**j for j in range(b+1))
        z = b*q
        for J in [0, 1, 2, p, 3*p]:
            lhs = sum(comb(N, j)*U**j for j in range(min(N, J)+1))
            # Integer comparison with the binomial generating function in (24).
            assert lhs*z**N <= (z*U)**J * (z+1)**N
            assert U <= 8**b*q
            cases += 1
    print("finite unordered counting checks:", cases)


if __name__ == "__main__":
    geometry()
    path()
    counting()
