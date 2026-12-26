"""Exact pin data, inverse by high coefficients, and failures of uniqueness."""
from itertools import product
from math import comb


def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def at(a, i):
    return a[i] if 0 <= i < len(a) else 0


def add(a, b, sign=1):
    return trim(at(a, j) + sign*at(b, j) for j in range(max(len(a), len(b))))


def mul(a, b):
    z = [0]*(len(a)+len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i+j] += x*y
    return trim(z)


def derivative(a):
    return trim(i*a[i] for i in range(1, len(a)))


def biased(counts):
    """Convert counts, not layer averages, to the diagonal mean."""
    n = len(counts)-1
    return trim(sum(counts[i]*(-1)**(j-i)*comb(n-i, j-i)
                    for i in range(j+1)) for j in range(n+1))


def data(n, f):
    layers = [0]*(n+1)
    pins = [[[0]*n for _ in range(2)] for _ in range(n)]
    for x in product((0, 1), repeat=n):
        if f(x):
            k = sum(x)
            layers[k] += 1
            for i, b in enumerate(x):
                pins[i][b][k-b] += 1
    grad = [add(biased(hi), biased(lo), -1) for lo, hi in pins]
    m = biased(layers)
    assert sum_polys(grad) == derivative(m)
    return m, grad, pins


def sum_polys(seq):
    total = ()
    for a in seq:
        total = add(total, a)
    return total


def recover(m, g):
    """Solve deg(M P' - G P) < deg M, normalizing at the two endpoints."""
    D = len(m)-1
    assert 0 < D and len(g) == D
    d, rem = divmod(g[-1], m[-1])
    assert rem == 0 and d >= 1
    p = [0]*(d+1)
    # Use a common scale to keep integers. Normalize by the value at one.
    p[d] = 1
    for i in range(d-1, 0, -1):
        r = add(mul(m, derivative(p)), mul(g, p), -1)
        c = at(r, D+i-1)
        p = [v*(d-i)*m[-1] for v in p]
        p[i] = c
    den = sum(p)
    assert den and all(v % den == 0 for v in p)
    p = tuple(v//den for v in p)
    assert len(add(mul(m, derivative(p)), mul(g, p), -1)) <= D
    return p


def table(n, u):
    return lambda x: (u >> sum(a << i for i, a in enumerate(x))) & 1


def increasing(n):
    for u in range(1, (1 << (1 << n))-1):
        if all(not (u >> x) & 1 or (u >> (x | (1 << i))) & 1
               for x in range(1 << n) for i in range(n)):
            yield table(n, u)


def exhaust():
    count = 0
    low = 0
    for ballot in increasing(4):
        p, dp, _ = data(4, ballot)
        for outer in increasing(3):
            f = lambda x: outer((ballot(x[:4]), *x[4:]))
            m, grad, _ = data(6, f)
            if len(m) != len(p)+2:
                continue
            g = sum_polys(grad[:4])
            assert recover(m, g) == p
            # Recover individual derivatives, cross multiplying.
            assert all(mul(grad[i], derivative(p)) == mul(dp[i], g) for i in range(4))
            count += 1
            low += len(p) < 5
    print(f"exhaustive capacity cases={count} degree below four={low}")


def majority(a, b, c):
    return int(a+b+c >= 2)


def graph(z):
    return (z[0] and z[1]) or (z[1] and z[2]) or (z[2] and z[3])


def host(x):
    return majority(majority(*x[:3]), majority(*x[3:6]), graph(x[6:]))


def swap(x):
    return host(x[:2]+(x[5],)+x[3:5]+(x[2],)+x[6:])


def small_host():
    # The graph placeholder uses four essential bits but has degree three.
    m, grad, pins = data(10, host)
    assert len(m) == 10
    assert data(10, swap) == (m, grad, pins)
    assert all(grad[6:])
    for s in (grad[:3], grad[3:6], grad[6:]):
        assert recover(m, sum_polys(s)) == (0, 0, 3, -2)
    def sections(f):
        masks = {tuple(f(x+y) for x in product((0, 1), repeat=3))
                 for y in product((0, 1), repeat=7)}
        return len(masks - {(0,)*8, (1,)*8})
    assert sections(host) == 1 < sections(swap)
    changed = sum(host(x) != swap(x) for x in product((0, 1), repeat=10))
    print(f"host degree={len(m)-1} changed={changed} distinct left sections={sections(swap)}")


def counterexample():
    def f(x):
        a, b, c, d, u, v, w = x
        if (u, v, w) == (1, 0, 0):
            return a & b
        if (u, v, w) == (0, 1, 1):
            return c | d
        return u & (v | w)
    g = lambda x: f(x[2:4]+x[:2]+x[4:])
    for x in product((0, 1), repeat=7):
        for j in range(7):
            y = x[:j]+(1,)+x[j+1:]
            assert f(x) <= f(y) and g(x) <= g(y)
    m, grad, pins = data(7, f)
    assert data(7, g) == (m, grad, pins)
    assert grad[:4] == [(0, 0, 1, -2, 1)]*4
    assert len(m) == 6 and m[-1] == 2
    x = (1, 0, 0, 0, 0, 1, 1)
    assert f(x) == 0 and g(x) == 1
    print(f"counterexample M={m} identical named pins with different ballot means")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    counterexample()
    small_host()
    exhaust()
