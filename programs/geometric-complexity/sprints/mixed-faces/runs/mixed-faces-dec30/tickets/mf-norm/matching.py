"""Finite arithmetic checks for norm.md. Only the standard library is needed."""
from fractions import Fraction as F
from itertools import product


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def neg(x):
    return tuple(-a for a in x)


def tensor(x, y):
    return tuple(a*b for a in x for b in y)


def tetrahedron():
    # Opposite signs define one axis. The four representatives sum to zero,
    # and any three form a basis. The inverse Gram map has a closed form.
    reps = [(a, b, a*b) for a, b in product((-1, 1), repeat=2)]
    assert all(dot(x, y) == 4*(x == y)-1 for x in reps for y in reps)
    words = reps + list(map(neg, reps))
    count = 0
    for mask in range(256):
        support = [i for i in range(8) if mask >> i & 1]
        sizes = [int(i in support) + int(i+4 in support) for i in range(4)]
        rank = min(sum(n > 0 for n in sizes), 3)
        leverage = F(0)
        for t, n in enumerate(sizes):
            if n == 0:
                continue
            # The only relation among all four axes has all coefficients one.
            # Choose the shortest representative in weighted Euclidean norm.
            shift = F(1, n)/sum(F(1, k) for k in sizes) if all(sizes) else F(0)
            f = {i: (1 if i < 4 else -1)*8*((i % 4 == t)-shift)/sizes[i % 4]
                 for i in support}
            moment = tuple(sum(f[i]*words[i][j] for i in support)/8 for j in range(3))
            assert moment == reps[t]
            if all(sizes):
                assert sum(((j == t)-shift)/sizes[j] for j in range(4)) == 0
            norm2 = sum(v*v for v in f.values())/8
            leverage += n*norm2/8
            count += 1
        assert leverage == rank

    # Tensor dual basis on nine directions. Fix a word on one side,
    # flip that factor when needed, and use the surviving singleton.
    columns = reps[:3]
    dual = [tuple(F(u-v, 4) for u, v in zip(x, reps[3])) for x in columns]
    basis = [tensor(x, y) for x, y in product(columns, repeat=2)]
    dbasis = [tensor(x, y) for x, y in product(dual, repeat=2)]
    assert all(dot(x, y) == (i == j) for i, x in enumerate(basis) for j, y in enumerate(dbasis))
    assignments = 0
    for side, q in product(range(2), words):
        used = set()
        matrix = [[F(0)]*9 for _ in range(9)]
        for l, pair in enumerate(product(columns, repeat=2)):
            slot = list(pair)
            sign = 1
            if pair[side] == q:
                slot[side] = neg(q)
                sign = -1
            slot = tuple(slot)
            assert slot not in used and slot[side] != q
            used.add(slot)
            # f equals 64 times the correcting sign on one word pair.
            z = tensor(*slot)
            for i, j in product(range(9), repeat=2):
                matrix[i][j] += dbasis[l][i]*sign*z[j]/4
        assert all(matrix[i][j] == F(i == j, 4) for i, j in product(range(9), repeat=2))
        assignments += 1
    return count, assignments


def price_cut():
    # Build full feasible assignment prices, including an unused zero price.
    # On any incident edge the least allowed cost is max(0, a-price).
    tests = [0, 0]
    d = 4
    for p in product((0, 2, 4), repeat=d):
        s = sorted(p)[1]
        for costs in product((0, 1, 2, 5), repeat=d):
            a = [x+y for x, y in zip(p, costs)]
            for t in (0, 1, 2):
                heavy = [i for i in range(d) if costs[i] > 2*t]
                if not heavy:
                    continue
                high = [i for i in heavy if a[i] > s+t]
                if 2*len(high) >= len(heavy):
                    T = high
                    K = [x for x in p if x <= s]
                    tests[0] += 1
                else:
                    T = [i for i in range(d) if p[i] >= s]
                    K = [x for x in p if x < s-t]
                    tests[1] += 1
                assert 4*len(T)*len(K) >= len(heavy)*d
                assert all(a[i]-price > t for i in T for price in K+[0])
    return tests


if __name__ == "__main__":
    print("supported directions and matched tensor bases", tetrahedron())
    print("price cuts by branch", price_cut())
