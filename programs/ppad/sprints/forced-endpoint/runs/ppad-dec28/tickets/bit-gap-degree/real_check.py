"""Exact rational reconstruction of the two real extensions and level tests."""
from fractions import Fraction as Q
from math import comb, prod


def heights(k, t, u):
    m = 2*k-1-t
    radius = (2*k-1)//3
    return list(range(radius-u+1))+list(range(m-radius+t-u, m+1))


def weights(nodes):
    return [Q(1, prod(x-y for y in nodes if x != y)) for x in nodes]


def value(P, k, x):
    return sum(a * k**i * x**j for (i, j), a in P.items())


def degree(P):
    return max((i+j for (i, j), a in P.items() if a), default=0)


def roots(xs):
    """Ordinary coefficients of product (X-x)."""
    c = [1]
    for x in xs:
        c = [a-x*b for a, b in zip([0]+c, c+[0], strict=True)]
    return c


def correct(P, n, k, nodes, values):
    if not nodes:
        return
    factor = list(range(k+1, n+1))
    base = prod(k-i for i in factor)
    residual = [(y-value(P, k, x))*weight/base for x, y, weight
                in zip(nodes, values, weights(nodes), strict=True)]
    coeffs = [Q(0)]*len(nodes)
    for x, delta in zip(nodes, residual, strict=True):
        for j, a in enumerate(roots(y for y in nodes if y != x)):
            coeffs[j] += delta*a
    for i, b in enumerate(roots(factor)):
        for j, a in enumerate(coeffs):
            P[i, j] = P.get((i, j), Q(0))+a*b


def replay(n, t, u, v):
    # t supplied faces, u supplied ones, v supplied positives.
    e = 2 if v else 1
    ks = range(n, t-v, -1)
    nodes = {k: heights(k, t, u) for k in ks}
    d = len(nodes[n])-1
    lead, rho = {}, {}
    for k in ks:
        X = nodes[k]
        m = 2*k-1-t
        assert len(X) == 2*((2*k-1)//3)+2-t
        factors = weights(X)
        # The moments are proportional to averages of monomials on each layer.
        for i in range(len(X)-1):
            assert not sum(w*comb(x, i) for w, x in zip(factors, X))
        lead[k] = sum(w for w, x in zip(factors, X) if x+u >= k)
        assert len(X) == 1 or lead[k] != 0
        if m:
            rho[k] = Q(-1, m-1) if e == 2 else Q(k-v, m)
    P, G, total = {}, {}, {}
    if n % 3 == 0:
        assert abs(lead[n]) < abs(lead[n-1])
        G[0, d-e] = (lead[n]-lead[n-1])/(rho[n]-rho[n-1])
        for k in ks:
            interior = [x for x in nodes[k] if e <= x <= 2*k-1-t-e]
            correct(G, n, k, interior, [Q(0)]*len(interior))
        assert degree(G)+e <= d
    tested = 0
    for k in ks:
        p, q = k-v, k-1-t+v
        m = p+q

        def R(x):
            if not m:
                return Q(0)
            return Q(p*x, m) if e == 1 else Q(x*(m-x), m-1)

        labels = [Q(x+u >= k) for x in nodes[k]]
        correct(total, n, k, nodes[k], labels)
        correct(P, n, k, nodes[k], [y-R(x)*value(G, k, x)
                                   for x, y in zip(nodes[k], labels)])
    assert degree(total) == d+int(n % 3 == 0)
    assert degree(P) <= d
    for k in ks:
        p, q = k-v, k-1-t+v
        for x in nodes[k]:
            target = int(x+u >= k)
            assert value(total, k, x) == target
            y, z = value(P, k, x), value(G, k, x)
            for a in range(max(0, x-q), min(p, x)+1):
                b = x-a
                assert y+z*(a if e == 1 else (a-b)**2) == target
                tested += 1
    return tested


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    cases = [(n, t, u, v) for n in range(1, 16) for t in (0, 1)
             for u in range(t+1) for v in range(t+1) if n > t-v]
    print(len(cases), 'cap and list types,', sum(replay(*case) for case in cases),
          'forced count evaluations')
