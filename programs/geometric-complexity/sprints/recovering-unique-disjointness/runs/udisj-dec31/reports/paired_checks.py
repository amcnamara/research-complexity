"""Exact small checks on spin coefficients, moment costs and block prices."""
from fractions import Fraction
from itertools import combinations, product
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def fourth_moment():
    # Two primaries, one product, a fixed auxiliary label for each.
    m = 6
    signs = (-1, 1)
    edges = list(combinations(range(m), 2))
    rng = Random(505)
    C = [[rng.randint(-7, 7) for _ in edges] for _ in range(m)]
    D = [[0]*m for _ in range(m)]
    other = 0
    for i in range(m):
        for j, (a, b) in enumerate(edges):
            if i in (a, b):
                D[i][a + b - i] = C[i][j]
            else:
                other += C[i][j]**2
    base = sum(dot(row, row) for row in D)
    evaluations = {}
    for spin in product(signs, repeat=m):
        Y = [spin[a]*spin[b] for a, b in edges]
        evaluations[spin] = [dot(row, Y) for row in C]
    cases = 0
    for i, j in product((0, 1), repeat=2):
        for alpha in ((i, j, -2*i*j), (0, 0, -2*i*j)):
            for x, y in product((0, 1), repeat=2):
                f = (x, y, x*y)
                hits = sum(w for a, w in zip(alpha, f, strict=True) if a)
                linear = quadratic = cubic = 0
                centered = [0]*m
                for swap in product((0, 1), repeat=m//2):
                    # Coefficients and errors are doubled to stay integral.
                    g, literal = [0]*m, [1]*m
                    for a, (w, s, val) in enumerate(zip(alpha, swap, f, strict=True)):
                        g[2*a+s], g[2*a+1-s] = -w, w
                        literal[2*a+s] = 1-2*val
                    q = [g[a]*literal[a] for a in range(m)]
                    mean = [alpha[a//2]*f[a//2] for a in range(m)]
                    for a in range(m):
                        centered[a] += q[a]-mean[a]
                    for eta in evaluations:
                        spin = tuple(u*v for u, v in zip(literal, eta, strict=True))
                        weights = [a*b for a, b in zip(g, eta, strict=True)]
                        assert dot(weights, spin) == 2*dot(alpha, f)
                        raw = dot(weights, evaluations[spin])
                        Ds = [dot(row, spin) for row in D]
                        l1 = dot(mean, Ds)
                        l2 = dot(q, Ds) - l1
                        l3 = sum(weights[a]*C[a][h]*spin[u]*spin[v]
                                 for h, (u, v) in enumerate(edges)
                                 for a in range(m) if a not in (u, v))
                        assert raw == l1 + l2 + l3
                        linear += l1**4
                        quadratic += l2**4
                        cubic += l3**4
                        cases += 1
                assert centered == [0]*m
                count = 2**(m + m//2)
                assert linear <= count*(3*8*hits*base)**2
                assert quadratic <= count*(9*8*base)**2
                assert cubic <= count*(27*12*other)**2
    return cases


def split_checks():
    cells = 0
    for k in range(1, 8):
        for a in range(1 << k):
            parts = [a & mask for mask in (0b1001001, 0b0010010, 0b0100100)]
            for b in range(1 << k):
                t = (a & b).bit_count()
                p = t*(t-1)//2
                ts = [(u & b).bit_count() for u in parts]
                ps = [v*(v-1)//2 for v in ts]
                cross = [x*y for x, y in combinations(ts, 2)]
                assert sum(ts) == t and sum(ps)+sum(cross) == p
                assert t-p <= sum(v-w for v, w in zip(ts, ps, strict=True)) <= len(parts)
                assert t+p == 3*(t-p)-2*(t-2*p)
                assert t-2*p + Fraction(1+t+p, 2) <= 2
                cells += 1
    return cells


def budget():
    fits = shortfalls = 0
    for nlog in (16, 32, 64, 128, 256, 512):
        n = 1 << nlog
        D = n*(n+1)//2
        for constant in (14, 24):
            k = (D**constant - 1).bit_length()
            m = k*(k+1)
            stride = 1 << ((k+63)//64)
            charge = k*(k-1)//2 + 128*stride + 2016*stride**2
            if charge + m*(m+1)//2 <= D:
                fits += 1
            else:
                # The spare-dimension test is essential outside the limit.
                assert m*(m+1)//2 > D
                assert D < k**6
                shortfalls += 1
    assert (fits, shortfalls) == (10, 2)
    return fits, shortfalls


if __name__ == "__main__":
    print(fourth_moment(), "coefficient tests,", split_checks(),
          "partition tests,", budget(), "size fits and shortfalls")
