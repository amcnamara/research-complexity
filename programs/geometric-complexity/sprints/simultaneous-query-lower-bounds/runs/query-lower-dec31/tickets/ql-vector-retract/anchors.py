"""Finite checks of cancellation visible in the input marginals."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product

from retention import rank


def margin(cells, lam):
    return [Counter({c: sum(t for v, t in zip(cells, lam) if v[i] == c)
                     for c in set(w[i] for w in cells)})
            for i in range(len(cells[0]))]


def rectangle_or_product(a):
    X = list(product(range(2), repeat=a))
    pairs = []
    for x in X:
        for i in range(a):
            for j in range(i):
                if not x[i] and not x[j]:
                    def flip(*pos):
                        return X.index(tuple(1-t if k in pos else t for k, t in enumerate(x)))
                    pairs.append((X.index(x), flip(i), flip(j), flip(i, j)))
    trades = rigid = 0
    for pre in permutations(X):
        for rect in pairs:
            rows = [pre[i] for i in rect]
            diff = (1, -1, -1, 1)
            if any(any(m.values()) for m in margin(rows, diff)):
                assert all(not any(m.values()) for m in margin([X[i] for i in rect], diff))
                trades += 1
                break
        else:
            for k in range(a):
                assert any(all((x[i] ^ pre[0][k]) == z[k]
                               for x, z in zip(X, pre)) for i in range(a))
            rigid += 1
    print("binary bijections", a, "visible trades", trades, "products", rigid)
    assert rigid == (8 if a == 2 else 48)


def genuine_binary():
    # Label i is the distinguished sign itself. The other label is
    # a product of two disjoint signs. Test both when the maps are rigid.
    X = list(product(range(2), repeat=2))
    collision = rectangle = rigid = 0
    for out in product(X, repeat=4):
        if len(set(out)) < 4:
            i, j = next((i, j) for i in range(4) for j in range(i) if out[i] == out[j])
            lam = [int(k == i) - int(k == j) for k in range(4)]
            collision += 1
        else:
            lam = [1 if x == y else -1 for x, y in out]
            if not any(any(m.values()) for m in margin(X, lam)):
                rigid += 1
                continue
            rectangle += 1
        ma = margin(X, lam)
        i = next(k for k, m in enumerate(ma) if m[1])
        images = [Q(t, 2*ma[i][1]) for t in lam]
        assert sum(images) == 0
        assert sum((2*z[i]-1)*v for z, v in zip(X, images)) == 1
        assert all(not any(m.values()) for m in margin(out, images))
        words = list(product((-1, 1), repeat=3))
        rows = []
        for x, y, z in words:
            cell = ((x+1)//2, (y*z+1)//2)
            if i == 1:
                cell = cell[::-1]
            rows.append([int(cell == c) for c in X] + [x, y, z])
        assert rank(rows) == 6
    print("binary pairs", collision, rectangle, rigid)
    assert (collision, rectangle, rigid) == (232, 16, 8)


def star():
    for a, q in product(range(2, 6), range(2, 6)):
        m = a*(q-1)
        e = [tuple(int(i == j) for j in range(m)) for i in range(m)]
        X = [(0,)*a] + [tuple(c if i == j else 0 for j in range(a))
                        for i in range(a) for c in range(1, q)]
        rows = [(-1,)*m] + e
        assert rank(rows) == m
        for j in range(m):
            assert sum(r[j] for r in rows) == 0
            assert all(sum(r[j] for x, r in zip(X, rows) if x[i] == c)
                       == int(j == i*(q-1)+c-1)
                       for i in range(a) for c in range(1, q))
    for a in range(2, 6):
        k = 6-a
        assert Q(a**(k-1) * k**k, (k+1)**(k+1)) < 1
    print("16 stars and four growth inequalities")


if __name__ == "__main__":
    genuine_binary()
    rectangle_or_product(2)
    rectangle_or_product(3)
    star()
