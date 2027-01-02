"""Structural checks of the positive slice at r=3. Only exact arithmetic."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from fixed_slice import shifts


def g(j):
    return (j-1)*(j-2)//2


def patterns(T, U):
    yield tuple((a,) for a in T)
    yield tuple(combinations(T, 2))
    yield tuple(product(T, U))
    yield tuple(tuple(sorted((i, i+1, j))) for i in U[::2] for j in U if j not in (i, i+1))


def projected_base(T, U, R):
    # Marginal on nonfillers after deleting a uniform position.
    p = defaultdict(Q)
    for group in patterns(T, U):
        for X in group:
            p[X] += Q(R-len(X), 4*len(group)*R)
            for x in X:
                p[tuple(i for i in X if i != x)] += Q(1, 4*len(group)*R)
    assert sum(p.values()) == 1
    return p


def moments(p):
    a, b = defaultdict(Q), defaultdict(Q)
    for X, prob in p.items():
        for i in X:
            a[i] += prob
        for ij in combinations(X, 2):
            b[ij] += prob
    return a, b


def proper(p, delta, n, R, A, eta):
    # Keep the uniform component symbolic, realizing the rest by patterns.
    a, b = moments(p)
    aa = {i: -eta*Q(R-1, 3*R) for i in range(n)}
    bb = {ij: Q(R-2, R*A)*delta[ij] - eta*Q(comb(R-1, 2), comb(3*R, 2))
          for ij in combinations(range(n), 2)}
    diff = dict(bb)
    for i in range(n):
        diff[i,] = aa[i]-sum(v for e, v in bb.items() if i in e)
    diff[()] = -eta-sum(diff.values())
    out = p.copy()
    for X, v in diff.items():
        assert X in p and p[X] > abs(v)
        out[X] += v
    assert min(out.values()) > 0 and sum(out.values()) + eta == 1
    h, z = moments(out)
    assert all(h[i] == a[i]+aa[i] for i in aa)
    assert all(z[e] == b[e]+bb[e] for e in bb)


def rigidity():
    # At most one baseline hit per variable, plus arbitrary marker hits.
    count = 0
    for a in range(5):
        for u, v, *d in product((-1, 0, 1), repeat=6):
            if a < [u, v, *d].count(-1):
                continue
            if any(g(a+j) for j in [u, v, u+v]):
                continue
            if any(g(a+j+x) for j in (u, v) for x in d):
                continue
            t = sum(map(abs, d))
            assert g(a) in (0, 1)
            assert all(j*sum(d) == g(a)*t for j in (u, v))
            assert sum(x*y for x, y in combinations(d, 2)) == comb(t, 2)
            if a == 3:
                assert t <= 1
            count += 1
    return count


def check(r=3):
    m = 3*r+2
    R = 2*m
    t, f = m+1, 3*m-1
    T, U = tuple(range(t)), tuple(range(t, t+2*m))
    n = t+2*m
    J = U[::2]
    data = J[:-2]
    q = r+2
    a, c = T[:2]
    D = 4*t*(t-1)*2*m*(2*m-2)*f*(f-1)
    E = prod(x-y for x, y in map(shifts, (r, r-1, f, f-1)))
    A = D << 80
    eta = Q(1, 1000*R**3*D)
    p = projected_base(T, U, R)
    assert n+f == 3*R
    assert all(p[X] >= Q(1, R*D) for j in range(3) for X in combinations(range(n), j))
    edges = tuple(combinations(data, 2))
    cases = [
        dict.fromkeys(edges, 0),
        {e: 3*int(set(e) <= set(data[:r]))+int(set(e) <= set(data[-r:])) for e in edges},
        {e: int(e == edges[0]) for e in edges},
        {e: (-1 if i == 0 else i % 7) for i, e in enumerate(edges)},
        dict.fromkeys(edges, -2),
    ]
    readings = 0
    for Y in cases:
        M = E*sum(Y.values())//comb(r, 2)
        b = {i: E*sum(v for e, v in Y.items() if i in e)//(r-1) for i in data}
        b.update(dict.fromkeys(J[-2:], M))
        z = defaultdict(int, {e: E*v for e, v in Y.items()})
        for i, j in combinations(J, 2):
            if j in J[-2:]:
                z[i, j] = b[i]
        for i in J:
            z[a, i] = -b[i]
        z[a, c] = M
        s = [sum(v for e, v in z.items() if i in e) for i in range(n)]
        assert sum(s) == (q-1)*(q-2)*M
        assert all(v % f == 0 for v in s) and sum(s) % (f*(f-1)) == 0
        proper(p, z, n, R, A, eta)
        for bits in product((0, 1), repeat=m):
            W = T + tuple(i+1-bit for i, bit in zip(J, bits))
            H = sum(b[i] for i in data if i in W)
            Z = E*sum(v for (i, j), v in Y.items() if i in W and j in W)
            h = sum(bits[-2:])
            assert sum(z[e] for e in combinations(W, 2)) == Z+(h-1)*H+g(h)*M
            readings += 1
    print(f"{len(cases)} images, {readings} tight readings, {rigidity()} local patterns")


if __name__ == "__main__":
    check()
