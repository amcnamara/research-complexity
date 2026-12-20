"""Integer generators, simultaneous slots and a correlated covariance control."""
from itertools import product
from fractions import Fraction as F


def inv(rows):
    n = len(rows)
    a = [[F(z) for z in row]+[F(i == j) for j in range(n)] for i, row in enumerate(rows)]
    for j in range(n):
        # Both matrices used here are positive definite.
        pivot = a[j][j]
        assert pivot > 0
        a[j] = [v/pivot for v in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [u - a[i][j]*v for u, v in zip(a[i], a[j])]
    return [r[n:] for r in a]


def covariance(d):
    words = range(1 << d)
    sets = [s for s in words if s.bit_count() >= 2]
    weight = [7**(v & 1)*3**int(v & 3 == 3)*5**int(v & 6 == 6) for v in words]
    p = [F(w, sum(weight)) for w in weight]

    def moment(s):
        return sum(p[v] for v in words if s & v == s)

    def cov(s, t):
        return moment(s | t) - moment(s)*moment(t)

    a = [1 << i for i in range(d)]
    b = inv([[cov(i, j) for i in a] for j in a])
    residual = [[cov(s, t) - sum(cov(s, i)*b[r][c]*cov(j, t)
                  for r, i in enumerate(a) for c, j in enumerate(a))
                 for s in sets] for t in sets]

    def h(v, s):
        return (-1)**((s ^ v).bit_count()) if v & s == v else 0

    precision = [[sum(h(v, s)*h(v, t)/p[v] for v in words)
                  for s in sets] for t in sets]
    assert residual == inv(precision)
    assert any(residual[i][j] for i in range(len(sets)) for j in range(i))
    print(d, len(sets), "first row", residual[0])


def exercise():
    # d=3, coordinates 12,13,23,123. All three singleton rows
    # plus a distinct original 12 row are available simultaneously.
    moves = [(1, 2), (1, 4), (2, 4), (3, 4)]
    sets = (3, 5, 6, 7)
    tested = 0
    for p, q, r, s in product(range(-2, 3), repeat=4):
        diff = [0]*8
        for v, z in zip(sets, (p, q, r, s)):
            diff[v] += z
            diff[0] += z*(v.bit_count()-1)
            for j in (1, 2, 4):
                if v & j:
                    diff[j] -= z
        n = sum(abs(v) for v in diff)//2
        stock = [6*n]*8
        returned = [0]*8
        for (i, j), z in zip(moves, (p+s, q, r, s)):
            old, new = (i, j), (0, i | j)
            if z < 0:
                old, new = new, old
            for w in old:
                stock[w] -= abs(z)
            for w in new:
                returned[w] += abs(z)
        assert min(stock) >= 0
        assert [u+v-6*n for u, v in zip(stock, returned)] == diff
        tested += 1
    print("simultaneous stock", tested)
    for common in (True, False):
        rows = [(x, y) for x, y in product(range(2), repeat=2) if not common or x == y]
        cross = sum(F((2*x-1)*(2*y-1), 4) for x, y in rows)/len(rows)
        assert cross == (F(1, 4) if common else 0)
        print("shared exchange", common, "cross covariance", cross)


if __name__ == "__main__":
    covariance(3)
    covariance(4)
    exercise()
