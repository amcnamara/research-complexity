"""Finite sibling classifier controls. All regression vectors use the true prefix metric."""
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(719)
counts = dict(operator=0, zero=0, grid=0, defects=0, hidden=0)


def kernel(p):
    # rows u, columns w, null conditional rows set to zero
    pi, mu = p.sum(1), p.sum(0)
    cond = np.divide(p, pi[:, None], out=np.zeros_like(p), where=pi[:, None] > 0)
    pair = p.T @ cond
    assert np.allclose(pair.sum(1), mu)
    return np.divide(pair, mu[:, None], out=np.zeros_like(pair), where=mu[:, None] > 0)


def matrix_test(d, n, m):
    def draw(shape):
        return rng.normal(size=shape) + 1j*rng.normal(size=shape)

    psi = draw((n, d))
    psi /= np.linalg.norm(psi, axis=1)[:, None]
    states = psi[:, :, None]*psi[:, None, :].conj()
    z, _ = np.linalg.qr(draw((m-1, d)))
    z = np.vstack([z, np.zeros(d)])
    effects = z[:, :, None].conj()*z[:, None, :]

    def measurement(a):
        return np.einsum('ij,wji->w', a, effects).real

    pi = rng.random(n)
    pi[0] = 0.
    pi /= pi.sum()
    q = np.array([measurement(x) for x in states])*pi[:, None]
    assert np.allclose(q.sum(1), pi)
    f = rng.integers(0, 2, size=m)
    sigma = np.einsum('u,uij->ij', pi, states)
    target = np.einsum('u,uij->ij', q @ f, states)
    nu = measurement(sigma)
    assert np.allclose(measurement(target), (kernel(q) @ f)*nu)
    for scale in (.0, .001, .04, .24):
        other = np.zeros_like(q)
        other[0, -1] = 1.
        p = (1-scale)*q+scale*other
        mu = p.sum(0)
        ap = np.einsum('u,uij->ij', p @ f, states)
        score = np.clip(np.divide(measurement(ap), nu, out=np.zeros_like(nu), where=nu > 0), 0, 1)
        exact = kernel(p) @ f
        assert mu @ abs(score-exact) <= 10*scale+1.e-11
        assert np.linalg.svd(target-ap, compute_uv=False).sum() <= 2*scale+1.e-11
        counts['operator'] += 1
        counts['zero'] += int(mu[-1] > 0)


def check_regression(n, m):
    p = rng.random((n, m))**4
    p[rng.random((n, m)) < .35] = 0.
    p[:, -1] = 0.
    p[:, 0] += 1.e-6
    p /= p.sum()
    pi, mu = p.sum(1), p.sum(0)
    g0 = np.divide(p, pi[:, None]*mu, out=np.zeros_like(p), where=mu > 0)
    phi = rng.uniform(-1., 1., size=(6, m))
    h = rng.choice([-1., 1.], size=m)
    c = np.eye(len(phi))+(phi*mu) @ phi.T
    g = 1 + ((g0-1)*mu) @ phi.T @ np.linalg.solve(c, phi)
    v = (g0-g) @ (mu*h)
    L = h - np.linalg.solve(c, phi @ (mu*h)) @ phi
    L -= L @ mu
    a = (pi*v) @ g0
    b = (pi*v) @ g
    mask = mu > 0
    assert np.allclose(a[mask], (kernel(p) @ L)[mask])
    assert np.allclose(v, (p @ L)/pi)
    if np.linalg.norm(v) > 1.e-6:
        counts['hidden'] += int(np.linalg.norm(a[mask]-L[mask]) > .01)
    R = 16.
    code = np.floor((.5+L/(2*R))*2**24).astype(int)
    result = np.zeros(m)
    for i in range(24):
        result += (kernel(p) @ ((code >> i) & 1))*2**(i-24)
    est = (result-.5)*2*R
    k = np.sign(est-b)
    vnew = (g0-g) @ (mu*k)
    assert vnew @ (pi*v) >= v @ (pi*v)-2*R*2**(-23)-1.e-11
    counts['defects'] += 1


for d in range(2, 5):
    for _ in range(32):
        matrix_test(d, 8, 11)
        check_regression(8, 11)
for J in (2, 4, 8, 16):
    for k in range(33):
        p = F(k, 32)
        answers = 0
        for j in range(1, J+1):
            c = F(j, J)
            # Deterministic label rule on a separate uniform symbol.
            a = sum(p*int(u < 2*J-j)+(1-p)*int(u < J-j) for u in range(2*J))/(2*J)
            assert 2*a-1 == p-c
            answers += int(a > F(1, 2))
            counts['grid'] += 1
        assert abs(F(answers, J)-p) <= F(1, J)
assert all(counts.values())
print(counts)
