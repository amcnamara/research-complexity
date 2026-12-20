"""Independent sector tests for the supported Gram converse. Python 3.13 + NumPy."""
from fractions import Fraction
import numpy as np


def barrier():
    """Localized high leverage plus a dense residual of small rank."""
    rng = np.random.default_rng(1701)
    n, m = 64, 6
    basis = np.zeros((n, 5))
    basis[0, 0] = 1
    basis[1:, 1:] = np.linalg.qr(rng.normal(size=(n - 1, 4)))[0]
    d = (basis * [1., .99, .6, .41, .01]) @ basis.T
    s = 2.
    start = phi = np.trace(np.linalg.inv(s * np.eye(n) - d))
    while len(d) > m:
        s -= 1 / phi
        assert s > np.linalg.eigvalsh(d)[-1]
        r = np.linalg.inv(s * np.eye(len(d)) - d)
        drop = np.sum(r*r, axis=0) / np.diag(r)
        i = np.argmax(drop)
        mask = np.arange(len(d)) != i
        d = d[np.ix_(mask, mask)]
        new = np.trace(np.linalg.inv(s * np.eye(len(d)) - d))
        assert abs(new - (np.trace(r)-drop[i])) < 1.e-9
        assert new <= phi + 1.e-9
        phi = new
    assert np.linalg.eigvalsh(d)[-1] < s <= 2-(n-m)/start + 1.e-10
    print("retained norm, barrier, initial bound", np.linalg.eigvalsh(d)[-1],
          s, 2-(n-m)/start)


def scales():
    """Exact potential, including empty stages. One selected sign per pair.
    The deletion schedule tests just the telescoping step, independent of prices.
    """
    powers = [0, 9, 125, 1024, 2000]
    m, k, depth = 1000, 4, 6
    n = m*len(powers)

    def h(f, t):
        return max(f-k*t, 0)

    def u(f, t):
        # Multiply U by 2^depth for integral arithmetic.
        return sum(h(f, t << j) << (depth-j-1) for j in range(depth)) + h(f, t << depth)

    charge = potential = target = Fraction()
    initial = max(powers)
    for j in range(initial, -1, -1):
        t = 1 << j
        for i in powers:
            if i > j:
                continue
            f = (m-1) << i
            charge += Fraction(f, t)
            assert 2*u(f, t)-u(f, 2*t) == ((h(f, t) << depth)
                    + h(f, t << depth)-h(f, t << (depth+1)))
            target += Fraction(h(f, t), t if j == initial else 2*t)
            if i == j:
                potential += Fraction(u(f, t), t << depth)
                for r in range(m, 0, -1):
                    x = (r-1)*t
                    assert r*(u(x, t)-u(max(0, x-t), t)) >= u(x, t)
    assert charge <= 4*n and potential <= target + Fraction(4*n, 1 << depth)
    print(initial+1, "stages, trace budget per pair, residual per pair",
          float(charge/n), float((potential-target)/n))


def leakage():
    """Two cliques joined by one weak bond. Unused signs give zero rows."""
    m, k, tau, delta = 64, 4, 2., .125
    j = np.kron(np.eye(2), np.eye(m)-np.ones((m, m)))
    j[0, m] = j[m, 0] = 1/128
    values, vectors = np.linalg.eigh(j)
    assert values[-1] <= tau
    clipped = np.maximum(-values-k*tau, 0)
    rank = np.count_nonzero(clipped)
    h = (vectors*clipped) @ vectors.T
    z = np.diag(np.diag(h)+delta*tau)-j
    assert np.min(np.diag(h)) >= tau/4
    assert np.linalg.eigvalsh(z)[0] > 0
    assert np.sum(np.linalg.eigvalsh(z)[:-rank]) <= delta*tau*2*m+tau*rank
    a = np.diag(z)**(-.5)
    g = a[:, None]*z*a
    blocked = (j == 0) & ~np.eye(len(j), dtype=bool)
    assert np.max(np.abs(h[blocked])) > 1.e-8
    assert np.all(g[blocked] == 0) and np.allclose(np.diag(g), 1)
    v = np.linalg.eigvalsh(g)
    cost = np.sum(v/(1+v))
    assert v[0] > 0 and cost <= 5*rank+4*delta*2*m
    print("forbidden entry before, after, cost", np.max(np.abs(h[blocked])),
          np.max(np.abs(g[blocked])), cost)


if __name__ == "__main__":
    barrier()
    scales()
    leakage()
