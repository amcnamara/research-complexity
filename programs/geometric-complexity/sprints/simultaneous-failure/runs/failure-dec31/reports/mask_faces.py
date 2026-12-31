"""Exact tests of the face and dimension arguments, using integer arithmetic."""
from itertools import product, combinations
from random import Random


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(row)
        for j in sorted(pivots):
            if v[j]:
                w = pivots[j]
                v = [w[j] * x - v[j] * y for x, y in zip(v, w)]
        if any(v):
            pivots[next(j for j, x in enumerate(v) if x)] = v
    return len(pivots)


for k in range(1, 5):
    pairs = list(combinations(range(k), 2))
    for x in product(range(2), repeat=k):
        for z in product(range(2), repeat=len(pairs)):
            costs = [x[i]*x[j] - 2*x[i]*u - 2*x[j]*u + 3*u
                     for (i, j), u in zip(pairs, z)]
            assert all(v >= 0 for v in costs)
            assert (sum(costs) == 0) == all(x[i]*x[j] == u
                                             for (i, j), u in zip(pairs, z))

rng = Random(81253)
tests = 0
for p in range(1, 7):
    for r in range(1, 4):
        n = (p + 1) * r
        normals = [[tuple(j == h for j in range(r)) +
                    tuple(-s * int(j == h) for s in mask for j in range(r))
                    for h in range(r)] for mask in product(range(2), repeat=p)]
        for _ in range(60):
            space = []
            for j in range(rng.randrange(n + 1)):
                if rng.randrange(2):
                    space.append(rng.choice(rng.choice(normals)))
                else:
                    space.append(tuple(rng.randrange(-1, 2) for _ in range(n)))
            d = rank(space)
            shared = [d + r - rank(space + rows) for rows in normals]
            for l in range(1, r + 1):
                assert sum(v >= l for v in shared) <= 2 ** (d // l)
            assert sum(2*d < p*v for v in shared) ** 2 <= 2 ** p
            tests += 1
print("Product faces through four bits and", tests, "row spaces verified.")
