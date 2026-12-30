"""Enumerate the order faces and their surviving right projections."""
from itertools import combinations, permutations, product
from shift import body, b, sides


def complete():
    L, R = sides
    for m in [(None,)*b, (3, 4, 5), (3, None, 5)]:
        K = list(body(m))
        proj = tuple(range(b)) + tuple((i, v) for i in range(b) for v in R)
        proj += tuple(combinations(R, 2))
        original = {tuple(g[u] for u in proj) for g in K}
        orders = [[a for a in permutations(L) if k is None or a[0] == k] for k in m]
        seen = set()
        for rows in product(*orders):
            face = []
            for j, g in enumerate(K):
                value = sum(g[e] for e in combinations(L, 2))
                value -= sum(a*g[i, u] for i, row in enumerate(rows)
                             for a, u in enumerate(row))
                assert value <= 0
                if not value:
                    face.append(j)
            assert {tuple(K[j][u] for u in proj) for j in face} == original
            seen.add(tuple(face))
        assert len(seen) == len(list(product(*orders)))
        print(m, len(seen), "faces, each retaining", len(original), "right projections")


def scalar():
    tests = 0
    for k in range(1, 7):
        family = set()
        for order in permutations(range(k)):
            r = [k-1-2*order.index(i) for i in range(k)]
            s = [max(0, a)+1 for a in r]
            t = [max(0, -a)+1 for a in r]
            face = set()
            for x in product((0, 1), repeat=k):
                tests += 1
                cut = sum(t[i] if x[i] else s[i] for i in range(k))
                cut += sum(x[i] != x[j] for i, j in combinations(range(k), 2))
                losses = sum((1-x[u])*x[v] for u, v in combinations(order, 2))
                assert sum(s) - cut == -2*losses
                if not losses:
                    face.add(x)
            assert len(face) == k+1
            family.add(frozenset(face))
        assert len(family) == len(list(permutations(range(k))))
    print(tests, "binary scores checked")


if __name__ == "__main__":
    complete()
    scalar()
