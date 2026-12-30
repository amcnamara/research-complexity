"""One compatible policy for (45) on all matching prices of the K4 test.

Affine forms have three raw entries followed by one coefficient for each
new hinge. An extra final hinge gives the one-moving-facet output.
"""
from itertools import product

from faces import GRID, P, dot, face
from switches import rank


def check():
    size = 3 + 4*5 + 1
    units = [tuple(int(i == j) for j in range(size)) for i in range(size)]

    def add(a, b, c=1):
        return tuple(x+c*y for x, y in zip(a, b, strict=True))

    def run(w):
        rows, z, h, mask = [], [], [], []

        def hinge(row, tie=0):
            value = dot(row[:3], w)+dot(row[3:3+len(h)], h)
            rows.append(row)
            z.append(value)
            h.append(max(0, value))
            mask.append(int(value > 0) if value else tie)
            return units[2+len(h)]

        def replacement(row):
            r = hinge(row)
            positive = z[-1] > 0
            a = hinge(r)
            b = add(row, hinge(add(r, row, -1)))
            out = add(b, hinge(add(a, b, -1), tie=int(not positive)))
            assert z[-1] == 0
            assert z[-2 if positive else -3] == 0
            return out

        v, x, y = units[:3]
        a, b, p = replacement(v), replacement(v), replacement(x)
        q = replacement(add(y, p, -1))
        out = replacement(add(add(a, b, -1), add(p, q)))
        hinge(out)
        assert len(rows) == 21
        assert h[-1] == max(0, w[1], w[2])
        lam = [0]*20+[1]
        raw = [0]*3
        for i in reversed(range(21)):
            d = lam[i]*mask[i]
            for k in range(3):
                raw[k] += d*rows[i][k]
            for j in range(i):
                lam[j] += d*rows[i][3+j]
        assert all(lam[i] == 0 for i in range(20) if z[i])
        assert tuple(raw) in face(P, w)
        return tuple(z), tuple(lam), tuple(mask), tuple(raw)

    values = {w: run(w) for w in GRID}
    opposing = 0
    for w, u in product(GRID, repeat=2):
        _, lam, mask, vertex = values[w]
        z = values[u][0]
        terms = [a * max(0, (1-2*s)*b) for a, s, b in zip(lam, mask, z, strict=True)]
        assert sum(terms) == max(0, u[1], u[2])-dot(vertex, u)
        opposing += min(terms) < 0
    assert opposing > 0
    return len(values), len(values)**2, opposing


def rank_example():
    # The cube at (-1,...,-1) has only its final comparison tied.
    for n in range(2, 11):
        rows = [[int(i == j) for j in range(n)] for i in range(n)]
        assert rank(rows) == n
        for twice in (0, 1, 2):
            coefficients = [twice-1]*n
            nonnegative = [row for row, a in zip(rows, coefficients, strict=True) if a >= 0]
            assert (rank(nonnegative) if nonnegative else 0) == (n if twice >= 1 else 0)


if __name__ == "__main__":
    rank_example()
    print("K4 prices, ordered pairs and pairs with negative terms", check())
