"""Exact tiny instance of construction.md. Standard library, no optimizations."""
from fractions import Fraction as Q
from itertools import product
from math import ceil

m, h, b = 4, 2, 2
D, L, N = m + 1, m // 2, 2**b
G = m*h + L*b
size = D + G
rho = [1 + Q(i + 1, m*m) for i in range(m)]
rows = []
cost = []
folds = []


def basis(i):
    return tuple(Q(i == j) for j in range(size))


def combine(*terms):
    return tuple(sum(a*v[j] for a, v in terms) for j in range(size))


def dot(row, w):
    return sum(a*x for a, x in zip(row, w))


def gate(row, weight=0):
    assert not any(row[D+len(rows):])
    rows.append(row)
    cost.append(weight)
    return basis(D+len(rows)-1)


def construct():
    z = basis(m)
    for i in range(m):
        f = basis(i)
        for j in range(h):
            p = 2**(2**j)
            cut = Q(p-1, p+1)
            s = combine((1, f), (-cut, z))
            f = combine((-1, z), (-Q(p+1, p), s), (Q((p+1)**2, p), gate(s)))
        folds.append(f)
    for l in range(L):
        x, y = (combine(*[(t**k, f) for t, f in zip(rho, folds)])
                for k in [2*l, 2*l+1])
        for j in reversed(range(1, b+1)):
            d = 2**j-1
            g = gate(combine((1, x), (d, y)), d)
            x = combine((1, x), (-2, g))
    assert len(rows) == G
    upper = cost[:]
    for i in reversed(range(m*h)):
        cost[i] = L*(1+sum(ceil(abs(rows[l][D+i]))*upper[l] for l in range(i+1, G)))
        upper[i] = 2*cost[i]


def project(bits):
    # Two independent substitutions, one reverse and one forward.
    t = []
    for i in reversed(range(G)):
        width = cost[i]+dot([r[D+i] for r in rows[i+1:]], t)
        assert width >= 1
        t.insert(0, bits[i]*width)
    vertex = combine(*zip(t, rows))[:D]
    signals = []
    for i, row in enumerate(rows):
        value = combine((1, row), *zip(row[D:], signals))[:D]
        signals.append(value + (0,)*G if bits[i] else (0,)*size)
    assert combine(*zip(cost, signals))[:D] == vertex
    return vertex


def evaluate(w):
    u, signs = [], []
    for row in rows:
        s = dot(row, w + u)
        signs.append((s > 0) - (s < 0))
        u.append(max(s, 0))
    return dot(cost, u), signs


def root(bits):
    y = Q(0)
    for j in reversed(range(h)):
        p = 2**(2**j)
        y = Q(p-1, p+1)+(y+1)*(Q(1, p+1) if bits[j] else -Q(p, p+1))
    assert -1 < y < 1
    return y


def paths(w):
    """Evaluate the split into blocks, indices, coordinate alternatives."""
    total, count = 0, 1
    for l in range(L):
        terms = []
        for a in range(N):
            value, factor = 0, 1
            for i in range(m):
                scores = []
                for bits in product([0, 1], repeat=h):
                    f, v = w[i], Q(0)
                    for j, bit in enumerate(bits):
                        p = 2**(2**j)
                        gap = f-Q(p-1, p+1)*w[m]
                        v += Q(cost[h*i+j], L)*bit*gap
                        f = -w[m] + ((1+p) if bit else -Q(1+p, p))*gap
                    scores.append(v+(a+a*a*rho[i])*rho[i]**(2*l)*f)
                value += max(scores)
                factor *= scores.count(max(scores))
            terms.append((value, factor))
        best = max(v for v, _ in terms)
        total += best
        count *= sum(c for v, c in terms if v == best)
    return total, count


def main():
    construct()
    masks = list(product([0, 1], repeat=G))
    vertices = {bits: project(bits) for bits in masks}
    assert len(set(vertices.values())) == 2**G
    centers = 0
    for bits in product([0, 1], repeat=m*h):
        w = [root(bits[i:i+h]) for i in range(0, m*h, h)]+[Q(1)]
        value, signs = evaluate(w)
        assert signs == [2*x-1 for x in bits]+[0]*(L*b)
        assert all(dot(vertices[bits+tail], w) == value
                   for tail in product([0, 1], repeat=L*b))
        assert paths(w) == (value, N**L)
        centers += 1
    # Enumerate all projected maximizers independently at selected prices.
    # At a front tie distinct optimal paths can project to the same vertex.
    sample = [[Q((i+1)*k % 13-6) for i in range(m)]+[Q(k % 7-3)] for k in range(31)]
    sample += [[Q(1, 3)]*m+[Q(1)], [Q(0)]*D, [root([0, 1])]*m+[Q(1)]]
    ties = set()
    for w in sample:
        value, signs = evaluate(w)
        vals = {bits: dot(v, w) for bits, v in vertices.items()}
        assert max(vals.values()) == paths(w)[0] == value
        winners = {bits for bits in masks if vals[bits] == value}
        assert winners == set(product(*[([0, 1] if s == 0 else [int(s > 0)])
                                        for s in signs]))
        ties.add(len(winners))
    print(G, "gates,", len(vertices), "different vertices,", centers, "full polygon ties")
    print(len(sample), "all-vertex tests, winner counts", sorted(ties))


if __name__ == "__main__":
    main()
