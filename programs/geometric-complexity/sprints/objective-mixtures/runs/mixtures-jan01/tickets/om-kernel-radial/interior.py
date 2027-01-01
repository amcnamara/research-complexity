"""A fixed contact layer with exact unequal changes and unchanged singles."""
from fractions import Fraction as F
from itertools import combinations, product


def example():
    labels = tuple(range(12))
    inside = (0, 1, 2)
    outside = labels[3:]
    V = set(inside)
    edges = tuple(combinations(labels, 2))
    layer = {t: [A for A in combinations(labels, 4) if len(V.intersection(A)) == t]
             for t in (1, 2)}
    p = {A: F(1, 2*len(layout)) for layout in layer.values() for A in layout}
    singles = [sum(a for A, a in p.items() if j in A) for j in labels]
    u, v = outside[-2:]
    e0, i0, i1, j0, j1 = list(combinations(outside[:-2], 2))[:5]
    step = F(1, 10**20)
    signs = set()
    checks = 0
    for x in product(range(9), repeat=2):
        q = p.copy()
        for (i, j), delta in zip((i0, i1, j0, j1), (x[0]+F(1, 2), x[1]+F(1, 2), 1, 3)):
            a = next(t for t in outside if t not in (i, j, u, v))
            for h, k, sign in ((i, j, 1), (i, u, -1), (j, v, -1), (u, v, 1)):
                q[tuple(sorted((0, a, h, k)))] += sign*step*delta
        assert sum(q.values()) == 1 and min(q.values()) > 0
        assert [sum(a for A, a in q.items() if j in A) for j in labels] == singles
        w = dict.fromkeys(edges, F(0))
        for A, weight in q.items():
            for e in combinations(A, 2):
                w[e] += weight
        trace = []
        for a, b in product(range(3), repeat=2):
            r = a*(w[j0]-w[e0])+b*(w[j1]-w[e0])
            for idx, i in enumerate((i0, i1)):
                diff = w[i]-w[e0]-r
                assert diff == step*(x[idx]+F(1, 2)-a-3*b)
                assert diff != 0
                trace.append(diff > 0)
                checks += 1
        signs.add(tuple(trace))
    assert len(signs) == 81
    return len(signs), checks


if __name__ == "__main__":
    print("distinct order patterns, strict comparisons", *example())
