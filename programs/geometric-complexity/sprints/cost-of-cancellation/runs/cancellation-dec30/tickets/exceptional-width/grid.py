"""Exact finite checks of the homogeneous folds and the bounded menu obstruction."""
from itertools import combinations, permutations, product


def schedule(B):
    r = B.bit_length()
    # (c, sign) means reflect a to c*b-a, or swap for None.
    round_ops = [(1 << j, 1) for j in range(r, -1, -1)] + [None]
    return [(0, -1)] + round_ops*r


def row(a, b, ops):
    # Features scaled by b^2 for integer tests.
    slots = []
    for op in ops:
        if op is None:
            u, pair = a*a-b*b, (b, a)
        else:
            c, sign = op
            u, pair = sign*b*(c*b-2*a), (c*b-a, b)
        slots.extend((max(0, u), max(0, -u)))
        if u < 0:
            a, b = pair
    assert b == 0
    return slots + [a*a]


def column(p, q, x, L, ops):
    # The tilt centered at p/q, multiplied by q^2.
    A, B, C = L*q*q, -2*L*p*q-x*q*q, L*p*p+x*p*q
    slots = []
    for op in ops:
        if op is None:
            k, reflected = C-A, (C, B, A)
        else:
            c, sign = op
            k = sign*(c*A+B)
            reflected = (A, -2*c*A-B, c*c*A+c*B+C)
        slots.extend((max(0, -k), max(0, k)))
        if k < 0:
            A, B, C = reflected
    assert A >= 0
    return slots + [A]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def tilts(B):
    ops = schedule(B)
    H = 1
    for op in ops:
        if op is not None:
            H *= 1+op[0]
    L = B*H+1
    vals = [(a, b) for b in range(1, B+1) for a in range(-b, b+1)]
    rows = {v: row(*v, ops) for v in vals}
    checks = ties = 0
    for (p, q), x in product(vals, (-1, 0, 1)):
        z = column(p, q, x, L, ops)
        for (a, b), entries in rows.items():
            d = a*q-b*p
            expected = L*d*d-x*d*b*q
            assert dot(entries, z) == expected
            assert (expected == 0) == (d == 0)
            checks += 1
            ties += d == 0
    print("height", B, "folds", len(ops), "tilts", checks, "ties", ties)


def table(W, N, points, support):
    # W contains integer vectors representing prices w=W/N, all of norm one
    # in the infinity norm. All slacks below are multiplied by N^2.
    L, D = 2*N+1, len(W[0])
    K = L*D+D+1
    h = {v: support(v) for v in W}
    checks = ties = 0
    for v in W:
        j = next(i for i, b in enumerate(v) if abs(b) == N)
        lam = K*N*N-L*dot(v, v)-N*h[v]
        assert lam >= 0
        # a is N^2 times the vertex of the addition.
        a = [2*L*N*b for b in v]
        a[j] += lam*(v[j]//N)
        for w in W:
            for x in points:
                # Multiply both sides by another N to keep integers.
                total = N*(K*N*N+L*dot(w, w))-dot(w, a)-N*N*dot(w, x)
                target = N*N*(h[v]-dot(v, x))
                box = lam*(N-(v[j]//N)*w[j])
                tilt = [N*(L*(b-c)**2-N*y*(b-c)) for b, c, y in zip(w, v, x)]
                assert min(target, box, *tilt) >= 0
                assert total == target+box+sum(tilt)
                assert (total == 0) == (w == v and target == 0)
                checks += 1
                ties += total == 0
    print("rays", len(W), "points", len(points), "full entries", checks, "ties", ties)


def cube():
    W = {tuple(2*b//max(map(abs, a)) for b in a)
         for a in product(range(-2, 3), repeat=3) if any(a)}
    table(sorted(W), 2, list(product((-1, 1), repeat=3)), lambda v: sum(map(abs, v)))


def orders():
    n = 4
    edges = list(combinations(range(n), 2))
    P = 5
    W = set()
    for S in combinations(range(n), 2):
        payload = sorted(set(range(n))-set(S))
        for pattern in product(permutations(payload), repeat=len(S)):
            orders = dict(zip(S, pattern))
            v = [P if i in S else 1 for i in range(n)]
            for i, j in edges:
                if i in S and j in S:
                    v.append(-2*P)
                elif i not in S and j not in S:
                    v.append(2)
                else:
                    a, b = (i, j) if i in S else (j, i)
                    v.append(-1-2*orders[a].index(b))
            W.add(tuple(v))
    assert len(W) == 24
    words = [list(bits)+[bits[i]*bits[j] for i, j in edges]
             for bits in product(range(2), repeat=n)]
    table(sorted(W), 2*P, words, lambda v: P)


if __name__ == "__main__":
    for bound in (1, 2, 3, 8, 13):
        tilts(bound)
    cube()
    orders()
