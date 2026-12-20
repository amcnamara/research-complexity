"""Local matrix diagnostics for i20-rank-lifts, independent of asymptotic claims."""
from math import comb, pi
import numpy as np

rng = np.random.default_rng(20261220)


def complex_normal(*shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def adj(a):
    return a.conj().T


def norm2(a):
    return np.linalg.norm(a)**2


def test_defer():
    # Discrete ensemble with one zero outcome and a rank-deficient mean.
    d, r, k, m = 5, 3, 4, 11
    eig = np.array([0.77, 0.22999999, 1.e-8])
    basis = np.linalg.qr(complex_normal(d, r))[0]
    root = basis * np.sqrt(eig)
    whitened = adj(np.linalg.qr(complex_normal((m-1)*k, r))[0])
    cols = np.hstack([whitened, np.zeros((r, k))])
    amp = np.split(root @ cols, m, axis=1)
    inv = adj(basis) / np.sqrt(eig[:, None])
    c = [inv @ u for u in amp]
    effects = [z.conj() @ z.T for z in c]
    assert np.linalg.norm(sum(effects)-np.eye(r)) < 1.e-10
    assert np.linalg.norm(sum(u @ adj(u) for u in amp) - root @ adj(root)) < 1.e-12
    for u, e in zip(amp, effects):
        assert np.linalg.norm(root @ e.T @ adj(root) - u @ adj(u)) < 1.e-12
    # Two instruments act solely on memory. Keep Kraus flags local.
    first = np.linalg.qr(complex_normal(4*d, d))[0].reshape(2, 2, d, d)
    second = np.linalg.qr(complex_normal(6*d, d))[0].reshape(2, 3, d, d)
    direct, delayed, wrong = [], [], []
    for u, z in zip(amp, c):
        for f in first:
            for g in second:
                ops = [b @ a for a in f for b in g]
                direct.append(sum(norm2(w @ u) for w in ops))
                vec = np.column_stack([(w @ root).ravel() for w in ops])
                delayed.append(norm2(np.kron(np.eye(d), z.T) @ vec))
                wrong.append(norm2(np.kron(np.eye(d), adj(z)) @ vec))
    assert abs(sum(direct) - 1) < 1.e-12
    err = np.linalg.norm(np.subtract(direct, delayed), 1)
    bad = np.linalg.norm(np.subtract(direct, wrong), 1)
    assert err < 1.e-11 and bad > 0.01
    print(f"deferred L1 {err:.3g}, conjugation control {bad:.5g}")


def test_angles():
    # Independent Gauss quadratures for full mass and separated factors.
    m = 9
    count, err = 0, 0.
    for k in range(1, m):
        delta = pi / 2**k
        step = pi / 2**m
        a = np.arange(2**k)[:, None] * delta
        offset = np.arange(2**(m-k))[None, :] * step

        def quad(order):
            z, v = np.polynomial.legendre.leggauss(order)
            return offset[:, :, None] + (z + 1) * step / 2, v * step / 2

        x, w = quad(12)
        y, w2 = quad(17)
        for j in range(11):
            left = np.hstack([np.sin(a)**i * np.sin(a+delta)**(j-i)
                              for i in range(j+1)])
            right = np.vstack([comb(j, i) * (
                ((np.sin(delta-x)/np.sin(delta))**i
                 * (np.sin(x)/np.sin(delta))**(j-i)) @ w)
                for i in range(j+1)])
            assert min(left.min(), right.min()) >= -1.e-14
            raw = np.sin(a[:, :, None]+y)**j @ w2
            err = max(err, np.abs(raw-left @ right).max())
            count += raw.size
    assert err < 1.e-14
    print(f"polar masses {count}, max absolute error {err:.3g}")


def test_psd():
    err = 0.
    n = 7
    for _ in range(64):
        a, w = rng.normal(size=(2, n))
        a /= np.linalg.norm(a)
        w /= np.linalg.norm(w)
        u = a[:3]
        h = np.linalg.qr(rng.normal(size=(n, n)))[0][:3]
        b = (np.diag(2*u*u+np.roll(u*u, 1))-np.outer(u, u))/4
        v = h @ w
        target = (sum((u*u+np.roll(u*u, 1))*v*v)
                  - 2*sum(u[i]*u[j]*v[i]*v[j] for i in range(3) for j in range(i)))/4
        aa = (np.diag(2*v*v+np.roll(v*v, -1))-np.outer(v, v))/4
        ww, hh = np.outer(w, w), np.outer(h, h)
        rr = [np.kron(b, ww), np.kron(np.eye(3)-b, ww), ww]
        residual = np.eye(n) - h.T @ h
        for mat in [aa, np.eye(3)-aa, *rr, hh, residual]:
            assert np.linalg.eigvalsh(mat).min() > -1.e-12
        err = max(err, abs(target - u @ aa @ u),
                  abs(target - np.trace(rr[0] @ hh)),
                  abs(1-target-np.trace(rr[1] @ hh)-np.trace(ww @ residual)))
    assert err < 1.e-12
    print(f"two-segment PSD factors, max absolute error {err:.3g}")


if __name__ == "__main__":
    test_defer()
    test_angles()
    test_psd()
