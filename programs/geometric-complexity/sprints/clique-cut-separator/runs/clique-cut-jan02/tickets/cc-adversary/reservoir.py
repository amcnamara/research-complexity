"""Small exact checks for the signed fields and common background."""
from collections import Counter
from itertools import combinations, product
from random import Random


def edge_counts(masks):
    return Counter(e for mask in masks for e in combinations(sorted(mask), 2))


def g(j):
    return (j-1)*(j-2)//2


def plateau(r):
    blanks = list(range(2*r, 3*r))
    edges = list(combinations(range(3*r), 2))
    common = []
    for x, y in edges:
        mask = {x, y}
        pair = x//2 if x < 2*r else 0
        mask.update([2*pair, 2*pair+1])
        for z in blanks:
            if len(mask) < r:
                mask.add(z)
        assert len(mask) == r
        common.append(mask)
    counts = edge_counts(common)
    assert len(counts) == len(edges) and min(counts.values()) >= 1
    cases = 0
    for signs in product((0, 1), repeat=r):
        S = {2*i + bit for i, bit in enumerate(signs)}
        assert all(g(len(S & mask)) == 0 for mask in common)
        a, b = sorted(S)[:2]
        f, h = blanks[:2]
        D = set(blanks)
        T1, T2 = D - {f} | {a}, D - {h} | {b}
        T12 = D - {f, h} | {a, b}
        delta = edge_counts([D, T12])
        delta.subtract(edge_counts([T1, T2]))
        extra = D - {blanks[2]} | {a}
        V = edge_counts([T12, extra])
        assert all(32*r*V[e] >= delta[e] for e in edges)
        assert sum(g(len(S & mask))*x for x, mask in
                   [(1, D), (-1, T1), (-1, T2), (1, T12)]) == 1
        for C in combinations(range(r), r//2):
            A = {2*i for i in C} | set(blanks[:r-len(C)])
            assert len(A) == r and len(S & A) == sum(signs[i] == 0 for i in C)
            cases += 1
    return cases


def read(value, price):
    return sum(x for j, x in enumerate(price) if (value >> j) & 1)


def digits():
    rng = Random(908)
    checked = 0
    for c in range(1, 128):
        low, top = c.bit_length(), 14
        for h in range(low, top):
            bit = 1 << h
            same = ((c, 0), (c+bit, bit))
            move = ((bit, bit-c), (2*bit, 2*bit-c))
            for x, y in (same, move):
                assert x[0]-x[1] == y[0]-y[1] == c
                assert max(x+y) < 1 << (top+1)
            for _ in range(20):
                p = [rng.randrange(-100, 101) for _ in range(top+1)]
                q = [rng.randrange(-100, 101) for _ in p]

                def price(pair):
                    return read(pair[0], p) + read(pair[1], q)

                assert price(same[1])-price(same[0]) == p[h]+q[h]
                assert price(move[1])-price(move[0]) == p[h+1]+q[h]-p[h]
                w = sum(abs(p[j]+q[j]) + abs(p[j+1]+q[j]-p[j])
                        for j in range(low, top))
                scale = 1 << (top-low)
                assert sum(abs(p[j]*scale - p[top]*(1 << (j-low)))
                           for j in range(low, top)) <= scale*w
                a = rng.randrange(scale)
                assert abs((read(c + (a << low), p) - read(c, p))*scale
                           - a*p[top]) <= scale*w
                checked += 1
    return checked


def bases():
    # One determinant round in dimension two. Verify its simultaneous
    # domination on a small grid, including functionals with tied values.
    rng = Random(913)
    blocks = [[(rng.randrange(-5, 6), rng.randrange(-5, 6))
               for _ in range(4)] for _ in range(12)]

    def det(x, y):
        return x[0]*y[1]-x[1]*y[0]

    def cost(v, f):
        return v[0]*f[0]+v[1]*f[1]

    candidates = []
    for i, block in enumerate(blocks):
        for signs in product([-1, 1], repeat=len(block)):
            v = tuple(sum(s*x[j] for s, x in zip(signs, block)) for j in (0, 1))
            candidates.append((i, v))
    (a, x), (b, y) = max(combinations(candidates, 2),
                          key=lambda pair: abs(det(pair[0][1], pair[1][1])))
    assert det(x, y) != 0
    for _, v in candidates:
        assert max(abs(det(x, v)), abs(det(y, v))) <= abs(det(x, y))
    cases = 0
    for f in product(range(-10, 11), repeat=2):
        w = [sum(abs(cost(v, f)) for v in block) for block in blocks]
        assert max(w) <= 2 * max(w[a], w[b])
        for values, weight in zip(blocks, w):
            discounts = [sum(max(0, sign*cost(v, f)) for v in values[i::2])
                         for i in (0, 1) for sign in (-1, 1)]
            assert sum(discounts) == weight
        cases += 1
    return cases


if __name__ == "__main__":
    print("Common background pairs", sum(plateau(r) for r in range(4, 9)))
    print("Exact carry and reading checks", digits())
    print("Basis and discount checks", bases())
