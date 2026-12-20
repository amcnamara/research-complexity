"""Exact checks of the positive three-row, split-column and radial controls."""
from fractions import Fraction as F
from itertools import permutations


def det(a, b, c):
    return sum(a[i] * (b[i-2]*c[i-1] - b[i-1]*c[i-2]) for i in range(3))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def radial():
    # b is positive and centers three small perturbations of collinear deviations.
    # Arbitrary positive radial scales, independent of how KL solves for them.
    for n in range(3, 260):
        b = [F(n-1, 2*n), F(n-1, 2*n), F(1, n)]
        u = [[1, -1, 0], [-1, 1, 0], [1, 0, -1]]
        center = [dot(b, col) for col in zip(*u)]
        a = [1 + F(j, n) for j in (-1, 1, 2)]
        w = [p/s for p, s in zip(b, a)]
        q = [F(1, 3)] * 3
        k = [[y+s*(v-c)/6 for y, v, c in zip(q, row, center)]
             for row, s in zip(u, a)]
        assert all(sum(row) == 1 and min(row) > 0 for row in k)
        assert det(*k) != 0
        assert [dot(w, col)/sum(w) for col in zip(*k)] == q
    return 257


def tight():
    count = 0
    for n in range(2, 51):
        for d in range(1, n):
            # Unscaled rows. All have the same KL to uniform by permutation.
            for i, j, k in permutations(range(3)):
                row = [n] * 3
                row[i], row[j] = n+d, n-d
                rev = [2*n-x for x in row]
                third = [n] * 3
                third[i], third[k] = n+d, n-d
                z = [1] * 3
                z[k] = -2
                assert dot(row, z) == dot(rev, z) == 0
                assert dot(third, z) == 3*d
                assert abs(det(row, rev, third)) == 6*n*d*d
                count += 1
    return count


def split():
    count = 0
    for n in range(2, 51):
        for j in range(1, n):
            p = F(j, n)
            b = [p/4, (1-p)/4, F(3, 4)]
            for delta in (0, p*(1-p)/8, -p*(1-p)/8):
                a = [3*p/4 + delta, 3*(1-p)/4 - delta, F(1, 4)]
                assert min(a) > 0 and sum(a) == sum(b) == 1
                assert len({x/y for x, y in zip(a, b)}) == 2 + bool(delta)
                count += 1
    return count


if __name__ == "__main__":
    print("permuted tight triples", tight(), "split columns", split(),
          "radial weight tests", radial())
