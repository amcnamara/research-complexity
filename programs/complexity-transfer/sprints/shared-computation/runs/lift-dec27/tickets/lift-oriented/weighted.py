"""Small checks for private weights and support restrictions."""
from itertools import product
from random import Random


def rank(rows, p):
    bank = {}
    for r in rows:
        v = [x % p for x in r]
        while any(v):
            j = next(i for i, x in enumerate(v) if x)
            if j not in bank:
                bank[j] = [a*pow(v[j], -1, p) % p for a in v]
                break
            v = [(a-v[j]*b) % p for a, b in zip(v, bank[j])]
    return len(bank)


def triangular():
    count = 0
    for word in product(range(2), repeat=12):
        rows = [(0, 0, *word[:2]), (0, 0, *word[2:4]), word[4:8], word[8:]]
        pruned = [*rows[:2], (*rows[2][:2], 0, 0), (*rows[3][:2], 0, 0)]
        for p in (2, 3, 5):
            assert rank(pruned, p) <= rank(rows, p)
            count += 1
    print("triangular restrictions", count)


def weights():
    count = 0
    for p in (2, 3, 5):
        for a, b, c, d in product(range(p), repeat=4):
            if not a*b*c*d:
                continue
            row = [a, c]
            col = [1, b*pow(a, -1, p)]
            f = [1, d*a*pow(b*c, -1, p)]
            table = [row[i]*col[j]*f[i*j] % p for i in range(2) for j in range(2)]
            assert table == [a, b, c, d]
            count += 1
    print("normalized weights", count)


def support():
    rng = Random(20261227)
    count = 0
    for p in (2, 3, 5):
        for _ in range(10):
            # Three sites, an arbitrary excluded corner at each.
            corners = [rng.randrange(4) for _ in range(3)]
            def bad(x, y):
                return sum((2*(x >> i & 1)+(y >> i & 1) == c) << i
                           for i, c in enumerate(corners))
            def restrict(H, test):
                return [[v if test(x, y) else 0 for y, v in enumerate(row)]
                        for x, row in enumerate(H)]
            for k in (0, 1, 2):
                t = [[rng.randrange(p) if bad(x, y).bit_count() <= k else 0
                      for y in range(8)] for x in range(8)]
                exact = [restrict(t, lambda x, y: bad(x, y) == f) for f in range(8)]
                contain = [restrict(t, lambda x, y: bad(x, y) & f == f) for f in range(8)]
                for j, u in enumerate(exact):
                    for x, y in product(range(8), repeat=2):
                        assert u[x][y] == sum((-1)**((f ^ j).bit_count())*v[x][y]
                                              for f, v in enumerate(contain) if f & j == j)
                    for i in range(3):
                        active = 1 << i
                        assert rank(restrict(u, lambda x, y: not x & y & active), p) <= rank(u, p)
                count += 1
    print("exception decompositions", count)


if __name__ == "__main__":
    triangular()
    weights()
    support()
