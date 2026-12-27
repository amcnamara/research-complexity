"""Check the coefficient comparison by grouping common and single positions."""
from itertools import combinations_with_replacement
from math import comb
from counts import rank_law, span


def splits(rows, d, v, t, fixed=()):
    n = len(rows)
    totals = [0]*(n+1)
    weights = [int(2**(d*t)*rank_law(t, i)[i]) for i in range(d+1)]
    for mask in range(1 << n):
        s = tuple(row for i, row in enumerate(rows) if mask >> i & 1)
        other = tuple(row for i, row in enumerate(rows) if not (mask >> i & 1))
        totals[len(s)] += weights[d-span(s+fixed)]*weights[d-span(other+fixed+(v,))]
    return totals


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def pad(q, z):
    n = len(q)-1
    assert (z+n) % 2 == 0
    a = (n+z)//2
    return sum((choose(z, a-j)-choose(z, a+1-j))*x for j, x in enumerate(q))


def plane():
    checks = 0
    # Up to changing the basis, a nonzero compulsory subspace in dimension two
    # leaves dimension zero or one. Test directly over dimensions one and two.
    for d in (1, 2):
        for n in range(9):
            for rows in combinations_with_replacement(range(1, 2**d), n):
                for t in range(4):
                    for v in (0, 1):
                        q = splits(rows, d, v, t)
                        assert all(q[j] >= q[n+1-j] for j in range(1, (n+1)//2+1))
                        assert all((k-1)*q[k] <= (n-k+1)*q[k-1] for k in range(3, n+1))
                        assert all(pad(q, z) >= 0 for z in range(n % 2, 9, 2))
                        checks += 1
    print("nonzero split comparisons", checks)


def direct():
    for rows in [(0, 0, 1, 2), (0, 1, 1, 3, 2, 3), (0, 0, 0, 0)]:
        for fixed in [(), (3,), (1, 2)]:
            for t in (0, 1, 2):
                q = splits(rows, 2, 2, t, fixed)
                k = len(rows)//2
                q2 = splits(tuple(x for x in rows if x), 2, 2, t, fixed)
                assert q[k]-q[k+1] == pad(q2, rows.count(0)) >= 0
    print("twenty-seven direct checks of zero padding")


if __name__ == "__main__":
    plane()
    direct()
