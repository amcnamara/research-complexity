"""Exhaustive small product tests for the nested-section estimate."""
from fractions import Fraction as F
from itertools import product


def all_pairs():
    # Singular marginals and atoms larger than a strip width are allowed.
    for a in product(range(3), repeat=6):
        if not sum(a):
            continue
        p = [[F(v, sum(a)) for v in a[:3]], [F(v, sum(a)) for v in a[3:]]]
        u = [sum(row) for row in p]
        v = [sum(col) for col in zip(*p)]
        q = [[x*y for y in v] for x in u]
        # In two rows, the signed difference has zero margins.
        cut = sum(max(x-y, 0) for x, y in zip(p[0], q[0]))
        yield p, u, v, q, cut


def check():
    count = 0
    n = 3
    for p, u, v, q, cut in all_pairs():
        for x, y, z in product(range(3), repeat=3):
            if y+z > 2:
                continue
            t = [[F(i*j, 4) for j in (y, z, 2-y-z)] for i in (x, 2-x)]
            sections = [{j for j in range(3) if t[i][j] > q[i][j]}
                        for i in range(2) if u[i]]
            assert min(sections, key=len) <= max(sections, key=len)
            gain = sum(min(p[i][j], t[i][j])-min(q[i][j], t[i][j])
                       for i in range(2) for j in range(3))
            excess = F()
            bins = {}
            for i in range(2):
                if not u[i]:
                    continue
                s = {j for j in range(3) if t[i][j] > q[i][j]}
                k = min(n-1, int(n*sum(v[j] for j in s)))
                bins.setdefault(k, []).append((i, s))
            for group in bins.values():
                union = set.union(*(s for _, s in group))
                for i, s in group:
                    assert sum(v[j] for j in union-s) <= F(1,n)
                    excess += sum(p[i][j] for j in union)-sum(q[i][j] for j in s)
            assert gain <= excess <= n*cut + F(1,n)
            count += 1
    print("nested sections", count)


if __name__ == "__main__":
    check()
