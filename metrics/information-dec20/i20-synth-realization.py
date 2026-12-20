"""Numerical checks of the Gram formulas and rounding bound. No SDP solver."""
import numpy as np

rng = np.random.default_rng(20261220)


def z(*shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def adj(x):
    return x.conj().T


def gram(x):
    return adj(x) @ x


def check(x, y):
    np.testing.assert_allclose(x, y, atol=1e-10, rtol=1e-10)


def one_step(r, d, singular):
    f, n, k = d*d + d, 4, 2
    # A previous prefix frame with orthonormal columns.
    c = np.linalg.qr(z(n*f, r))[0].reshape(n, f, r)
    g = [gram(v) for v in c]
    b = z(n, k, f*f, d)
    if singular:
        b[0] = 0
        b[:, :, :, -1] = 0
    b /= np.linalg.norm(b)
    t = np.stack([sum(adj(np.kron(c[u], np.eye(f))) @ b[u, a]
                      for u in range(n)) for a in range(k)])
    mass = np.linalg.norm(t)**2
    assert 0 < mass <= 1 + 1e-12
    test = t / np.sqrt(mass)
    # Form H by indices i,alpha then reconstruct Y without flag histories.
    h = [gram(v.reshape(r, f, d).transpose(1, 0, 2).reshape(f, r*d))
         for v in test]
    check(sum(np.trace(v) for v in h), 1)
    score = 0.
    p, q = [], []
    # A complex, non-projective last measurement.
    e = np.linalg.qr(z(3*d, d))[0].reshape(3, d, d)
    for u in range(n):
        for a in range(k):
            w = np.kron(c[u], np.eye(f)) @ test[a]
            y = np.einsum("ik,ibkc->bc", g[u], h[a].reshape(r, d, r, d))
            check(y, gram(w))
            x = adj(b[u, a]) @ w
            at = gram(b[u, a])
            block = np.block([[at, x], [adj(x), y]])
            assert np.linalg.eigvalsh(block).min() >= -1e-10
            score += np.trace(x).real
            for v in e:
                p.append(np.trace(at @ gram(v).T).real)
                q.append(np.trace(y @ gram(v).T).real)
    check(score, np.sqrt(mass))
    check([sum(p), sum(q)], [1, 1])
    assert np.linalg.norm(np.subtract(p, q), 1)/2 <= np.sqrt(1-mass)+1e-10
    # Compare whitening of the projected image to direct matrix multiplication.
    val, vec = np.linalg.eigh(sum(gram(v) for v in test))
    keep = val > 1e-10
    white = vec[:, keep] / np.sqrt(val[keep])
    frame = [np.kron(v, np.eye(f)) @ ta @ white for v in c for ta in test]
    check(gram(np.vstack(frame)), np.eye(sum(keep)))
    for u in range(n):
        for a in range(k):
            ta = test[a] @ white
            check(gram(frame[k*u+a]), adj(ta) @ np.kron(g[u], np.eye(f)) @ ta)


def rounding():
    # Mixed state as columns of a matrix. Prefix dimension two, four sites.
    root = z(16, 3)
    root /= np.linalg.norm(root)
    u = np.ones((1, 1))
    loss = 0.
    for t in range(1, 4):
        v = np.linalg.qr(z(2**t, 2))[0]
        w = np.kron(u, np.eye(2))
        u = np.linalg.qr(w @ (adj(w) @ v))[0]
        for frame in [v, u]:
            proj = np.kron(frame @ adj(frame), np.eye(2**(4-t)))
            rejected = np.linalg.norm(root - proj @ root)**2
            if frame is v:
                loss += rejected
            else:
                assert rejected <= loss + 1e-10


def pairs():
    for j in range(1, 21):
        s = 2.**(-j)
        a = np.sqrt([[1+s, 1-s], [1-s, 1+s]])/2
        lambda_top = np.linalg.svd(a, compute_uv=False)[0]
        check(lambda_top**2, (1+np.sqrt(1-s*s))/2)
        check(np.linalg.norm(np.ones(2) @ a / np.sqrt(2)), lambda_top)
        assert lambda_top <= np.exp(-s*s/8) + 1e-12


for i in range(48):
    one_step(1+i%2, 2+(i//2)%2, i%3 == 0)
    rounding()
pairs()
print("48 complex Gram and readout tests, 48 nested rounds, 20 pair spectra")
