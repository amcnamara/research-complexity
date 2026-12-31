"""Finite exact stress tests for simultaneous marginal ranks."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Q, row))
        for i in range(len(v)):
            if v[i]:
                if i not in basis:
                    basis[i] = [x / v[i] for x in v]
                    break
                v = [x - v[i] * y for x, y in zip(v, basis[i])]
    return len(basis)


def potential(tables, caps):
    costs = {}
    for mask in product([0, 1], repeat=len(tables)):
        rows = [v for t, bit in zip(tables, mask) if bit for v in t.values()]
        costs[mask] = rank(rows) + sum(c for c, bit in zip(caps, mask) if not bit)
    best = min(costs.values())
    return best, {m for m in costs if costs[m] == best}


def color(pair, a, q):
    x, y = pair
    return y if a == q else (x + a * y) % q


def project(table, a, q):
    out = {}
    for pair, v in table.items():
        z = color(pair, a, q)
        out[z] = tuple(x + y for x, y in zip(v, out.get(z, (0,) * len(v))))
    return out


def local():
    # All directions in the 5 by 5 plane. Any two different cells
    # coincide in just one of the six directions.
    q = 5
    cells = list(product(range(q), repeat=2))
    assert all(sum(color(x, a, q) == color(y, a, q) for a in range(q+1)) == 1
               for x in cells for y in cells if x != y)
    # Two occupied positions per table, so every pivot loses at most one seed.
    # Both tables have rows in a common two-dimensional space.
    vectors = list(product([-1, 0, 1], repeat=2))
    count = switched = cancelled = 0
    worst = Q(1)
    for x, y, z, w in product(vectors, repeat=4):
        tables = [{(0, 0): x, (1, 0): y}, {(0, 0): z, (0, 1): w}]
        caps = (1, 1)
        r, _ = potential(tables, caps)
        common = set(product([0, 1], repeat=2))
        total = 0
        for a in range(q + 1):
            image = [project(t, a, q) for t in tables]
            val, minimizers = potential(image, caps)
            total += val
            common &= minimizers
            cancelled += any(any(map(any, t.values())) and not any(map(any, p.values()))
                             for t, p in zip(tables, image))
        assert total >= q * r
        if r:
            worst = min(worst, Q(total, (q+1)*r))
        count += 1
        switched += not common
    assert worst == Q(5, 6) and switched and cancelled
    print("tables", count, "changing minimizers", switched,
          "complete cancellations", cancelled, "minimum ratio", worst)


def tree():
    # Four input signs and two levels, q=7, eight projections.
    # Any active set of <=4 cells loses at most three seeds per pivot.
    q, n, b, d = 7, 4, 8, 3
    rho = Q(b - d, b)
    X = list(product([-1, 1], repeat=n))
    colors = [tuple((x[i] + 1)//2 for x in X) for i in range(n)]
    kernels = [X]
    # Perturb Fourier projection with arbitrary multiples of a nonsingleton.
    for k in (1, 17, 10**20):
        kernels.append([tuple(x[i] + (i+1)*k*x[0]*x[1] for i in range(n)) for x in X])

    def table(seq, kernel):
        out = {}
        for label, v in zip(seq, kernel):
            out[label] = tuple(x + y for x, y in zip(v, out.get(label, (0,)*n)))
        return out

    for kernel in kernels:
        assert all(sum(x[j]*v[i] for x, v in zip(X, kernel)) == len(X)*(i == j)
                   for i in range(n) for j in range(n))
        paths = [colors]
        ranks, costs = [], []
        for level in range(3):
            r = s = 0
            nxt = []
            for path in paths:
                t = [table(seq, kernel) for seq in path]
                r += potential(t, [2**level]*len(t))[0]
                if level == 2:
                    s += sum(any(v) for v in t[0].values())
                    continue
                pairs = [list(zip(x, y)) for x, y in zip(path[::2], path[1::2])]
                joint = [table(seq, kernel) for seq in pairs]
                s += sum(sum(any(v) for v in j.values()) for j in joint)
                for a in range(b):
                    img = [[color(z, a, q) for z in seq] for seq in pairs]
                    assert all(table(seq, kernel) == project(j, a, q)
                               for seq, j in zip(img, joint))
                    nxt.append(img)
            ranks.append(Q(r, len(paths)))
            costs.append(Q(s, len(paths)*(len(path)//2 if level < 2 else 1)))
            paths = nxt
        assert ranks[0] == n and ranks[-1] <= costs[-1]
        assert all(ranks[i+1] >= rho * (ranks[i] - costs[i]) for i in range(2))
        assert sum(rho**(2-i)*c for i, c in enumerate(costs)) >= n*rho**2
        print("ranks", *ranks, "hits", *costs)


def scales():
    assert Q(3*48**4, 2**28) < Q(1, 2)
    for h in range(1, 81):
        n = 2**h
        q = 1 + isqrt((2**28)*n**3 - 1)
        u = 1024*n**3
        size = q*64**h + sum(q*q*64**i * (n//2**(i+1)) for i in range(h))
        assert size < q**2 * 64**h and size + u**2 <= u**3
        assert sum(Q(7,8)**i for i in range(h+1)) < 8
        assert n*Q(7,8)**h == Q(7,4)**h
    print("scales 1 through 80 passed")


if __name__ == "__main__":
    local()
    tree()
    scales()
