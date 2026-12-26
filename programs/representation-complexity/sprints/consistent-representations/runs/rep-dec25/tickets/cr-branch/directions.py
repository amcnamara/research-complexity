"""Exact controls for direction rounding, Gram interpolation and tree balancing."""
from collections import defaultdict
from itertools import combinations, product
from math import prod
from random import Random
from fractions import Fraction as F

from branch import contract, errors, join, step


def direction(v):
    total = sum(v) or F(1)
    return tuple(F(x)/total for x in v), total


def near(u, v, a):
    return all(x <= a*y and y <= a*x for x, y in zip(u, v, strict=True))


def representatives(candidates, m):
    a = 1+F(1, 4*m)
    labels = []
    table = {}
    for key, s in candidates.items():
        d, c = direction(s)
        label = next((v for v in labels if near(v, d, a)), None)
        if label is None:
            label = d
            labels.append(d)
        beta = a*c if any(d) else F(1)
        assert all(t <= beta*u <= (1+F(1, m))*t for t, u in zip(s, label))
        table[key] = label, beta
    assert all(not near(u, v, a) for u, v in combinations(labels, 2))
    return labels, table


def replay():
    """Both exact and scaled computations on six bits, with very different scales."""
    tree = (((0, 1), 2), ((3, 4), 5))
    width = 3
    m = 8*11*16**3*width
    e = F(1, 256*m)
    sizes = []
    tensors = {}
    transitions = {}
    raw = {}
    for i in range(6):
        raw[i] = [(F(1), F(1), F(i % 2)),
                  tuple(2**(2**i)*x for x in (1-e, 1-(i+1)*e, F(i % 2)))]
    raw[5][1] = (F(0),)*3
    raw[2][1] = (F(0), F(5), F(3))

    def make(v):
        if isinstance(v, int):
            return list(dict.fromkeys(direction(q)[0] for q in raw[v]))
        t = [[[F((i+2*j+k+1) % 4, 3) for k in range(width)]
              for j in range(width)] for i in range(1 if v == tree else width)]
        tensors[v] = t
        left, right = map(make, v)
        candidates = {(u, w): contract(t, u, w) for u, w in product(left, right)}
        labels, transitions[v] = representatives(candidates, m)
        sizes.append((len(candidates), len(labels)))
        return labels

    make(tree)
    assert any(a > b for a, b in sizes)
    scales = set()

    def run(v, bits, depth):
        if isinstance(v, int):
            g = raw[v][bits[v]]
            f, c = direction(g)
            return g, f, c, f, F(1)
        g1, a, c1, v1, e1 = run(v[0], bits, depth+1)
        g2, b, c2, v2, e2 = run(v[1], bits, depth+1)
        f, beta = transitions[v][a, b]
        c = c1*c2*beta
        t = tensors[v]
        g = contract(t, g1, g2)
        scaled = [[[w/beta for w in row] for row in block] for block in t]
        gv = contract(scaled, v1, v2)
        assert tuple(c*z for z in gv) == g
        p, h, A = step(depth, width)
        x, y = errors(v1, a, h/(8*A)), errors(v2, b, h/(8*A))
        z, pieces = join(scaled, f, a, b, x, y, p, h, A)
        assert z == errors(gv, f, h)
        total = (e1+e2)/4 + sum(k*q*q for k, q in pieces)
        assert total == 1-sum(w**p for w in z)
        return g, f, c, gv, total

    zeros = 0
    for bits in product(range(2), repeat=6):
        g, f, c, gv, total = run(tree, bits, 0)
        z = gv[0]/f[0] if f[0] else F(1)
        assert c*f[0]/2*(z*z+total) == g[0]
        zeros += not g[0]
        scales.add(c)
    print("projective replay, 64 inputs, zeros, distinct scales, pairs to labels",
          zeros, len(scales), sizes)


def independent(rows):
    basis = {}
    for i, row in enumerate(rows):
        x = list(map(F, row))
        for j, pivot in basis.items():
            if x[j]:
                q = x[j]
                x = [a-q*b for a, b in zip(x, pivot)]
        j = next((j for j, a in enumerate(x) if a), None)
        if j is not None:
            basis[j] = [a/x[j] for a in x]
            yield i


def kernel(x, y, k):
    return sum(a*b for a, b in zip(x, y))**k


def samples(points, k):
    gram = [[kernel(x, y, k) for y in points] for x in points]
    return [points[i] for i in independent(gram)]


def solve(mat, y):
    rows = [list(map(F, row+[a])) for row, a in zip(mat, y)]
    for j in range(len(y)):
        # The matrix is positive definite.
        rows[j] = [a/rows[j][j] for a in rows[j]]
        for i in range(len(y)):
            if i != j:
                q = rows[i][j]
                rows[i] = [a-q*b for a, b in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def moments():
    primes = (2, 3, 5, 7, 11, 13)
    dim = 5

    def powers(t):
        return tuple(t**i for i in range(dim))

    def propagate(ps, k):
        if len(ps) == 1:
            return samples([powers(1), powers(ps[0])], k)
        a, b = propagate(ps[:len(ps)//2], k), propagate(ps[len(ps)//2:], k)
        return samples([tuple(x*y for x, y in zip(u, v)) for u, v in product(a, b)], k)

    pts = [powers(prod(p**i for p, i in zip(primes, bits)))
           for bits in product(range(2), repeat=6)]
    ranks = []
    for k in (0, 1, 2, 4):
        basis = propagate(primes, k)
        full = samples(pts, k)
        assert len(basis) == len(full) == 1+k*(dim-1)
        ranks.append(len(full))
        rhs = lambda v: v[1]**k + 3*v[-1]**k
        gram = [[kernel(x, y, k) for y in basis] for x in basis]
        coef = solve(gram, list(map(rhs, basis)))
        for v in pts:
            assert sum(c*kernel(w, v, k) for w, c in zip(basis, coef)) == rhs(v)
    print("64 distinct points, homogeneous ranks and interpolation", ranks)


def packing():
    # q=64M. Witness one small normalized factor in each direction.
    q, n = 64, 6
    labels, _ = representatives(
        {i: (F(i), F(63-i)) for i in range(64)}, 1)
    for v, w in combinations(labels, 2):
        x, y = next((min(x, y), max(x, y)) for x, y in zip(v, w)
                    if max(x, y) > (1+F(16, q))*min(x, y))
        a = F(1)
        while a > (x or y):
            a /= 2
        if x:
            t = a*(-(-(q+2)*x // a))/q
            assert a <= t <= 3*a
        else:
            t = a/2
        assert (1+F(1, q))*x <= t and (1+F(1, q))*t <= y
        assert max(x/t, t/y)**(q*(n+1)) <= F(1, 2**(n+1))
    # Every subset exponent is different and survives multiplicative packing.
    wide = {i: (1, F(1, 16**i)) for i in range(64)}
    hard, _ = representatives(wide, 1)
    assert len(hard) == 64
    print("packed centers, separated unbounded-range directions", len(labels), len(hard))


def reduce_tree(n, seed):
    # Construct a full binary tree, contract the allowed edges round by round.
    rng = Random(seed)
    nodes = list(range(n))
    edges = []
    for parent in range(n, 2*n-1):
        for _ in range(2):
            j = rng.randrange(len(nodes)) if seed else -1
            edges.append((nodes.pop(j), parent))
        nodes.append(parent)
    rounds = 0
    while edges:
        s = len(edges)+1
        degree = defaultdict(int)
        for a, b in edges:
            degree[a] += 1
            degree[b] += 1
        eligible = [(a, b) for a, b in edges if min(degree[a], degree[b]) == 1
                    or degree[a] == degree[b] == 2]
        assert 4*len(eligible) >= s
        rng.shuffle(eligible)
        change = {}
        for a, b in eligible:
            if a not in change and b not in change:
                change[a] = change[b] = a
                assert degree[a]+degree[b]-2 <= 2
        def merge(i):
            return change.get(i, i)
        edges = [(merge(i), merge(j)) for i, j in edges if merge(i) != merge(j)]
        assert 20*(len(edges)+1) <= 19*s
        rounds += 1
    return rounds


if __name__ == "__main__":
    replay()
    moments()
    packing()
    rounds = [reduce_tree(n, seed) for n in (2, 3, 5, 10, 49, 128, 511)
              for seed in range(12)]
    print("balanced trees, maximum rounds", len(rounds), max(rounds))
