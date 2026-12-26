"""Small tests for the six rotations, changes of frame, and grid Fourier form."""
import numpy as np


def plane(i, j, t):
    t = np.asarray(t)
    g = np.broadcast_to(np.eye(5), t.shape+(5, 5)).copy()
    g[..., i, i] = g[..., j, j] = np.cos(t)
    g[..., i, j] = np.sin(t)
    g[..., j, i] = -np.sin(t)
    return g


def special(rng, n, d=5):
    a, r = np.linalg.qr(rng.normal(size=(n, d, d)))
    a *= np.sign(np.diagonal(r, axis1=-2, axis2=-1))[:, None, :]
    a[:, :, -1] *= np.sign(np.linalg.det(a))[:, None]
    return a


def transpose(a):
    return a.swapaxes(-1, -2)


def test_scale(rng, k, n=400):
    R = 2.0**(-2*k)
    q = 2**k
    a, c, m = (rng.integers(q, size=n) for _ in range(3))
    Z = int(q**.2)
    lam = R**.9
    theta = R
    D = round(q*theta/lam)
    t = np.arange(n) % 2
    j = c+(a*m)//q+D*t+rng.integers(Z, size=n)
    assert 0 <= j.min() and j.max() < 4*q
    U, V = np.sqrt(lam)*a/q, np.sqrt(lam)*m/q
    slots = (plane(1, 2, -U), plane(2, 0, -V), plane(1, 2, U),
             plane(2, 0, V), plane(1, 0, -lam*c/q), plane(1, 0, lam*j/q))
    direct = np.eye(5)
    for g in slots:
        direct = g @ direct
    predicted = plane(1, 0, lam*(j/q-c/q-(a/q)*(m/q)))
    err = np.linalg.norm(direct-predicted, axis=(-1, -2))
    assert max(err) <= 4*lam**1.5 + 1e-14
    end = np.linalg.norm((direct-plane(1, 0, t*theta))[:, :, 0], axis=-1)
    assert max(end) <= max(err) + lam*(Z+2)/q + 1e-14
    init = np.broadcast_to(np.eye(5), direct.shape).copy()
    init[:, 1:, 1:] = special(rng, n, 4)
    prev = init
    total = rounded = np.eye(5)
    b = 45
    for i, g in enumerate(slots):
        nxt = special(rng, n) if i < len(slots)-1 else np.eye(5)
        slot = nxt @ g @ transpose(prev)
        total = slot @ total
        encoded = np.trunc(np.clip(slot*2**b, -2**b+1, 2**b-1)) / 2**b
        rounded = encoded @ rounded
        prev = nxt
    assert np.max(abs(total - direct @ transpose(init))) < 1e-12
    assert np.max(abs((total-direct)[:, :, 0])) < 1e-12
    assert np.max(abs(rounded-total)) < (1+5*2.0**-b)**6-1
    return float(max(end)/R**1.25)


def grid(rng, q, D, Z):
    f = rng.normal(size=(q, 4*q))
    g = rng.normal(size=(q, q))
    a, m = np.indices((q, q))
    h = a*m//q
    j = h[:, :, None]+np.arange(q)
    w = g[None, :, :]
    direct = sum(np.mean(w*(f[a[:, :, None], j+D+u] -
                             f[a[:, :, None], j+u])) for u in range(Z))/Z
    L = 8*q
    F = np.fft.fft(f, L, axis=1)/L
    G = np.fft.fft(g, L, axis=1)/L
    total = 0j
    norms = []
    for k in range(1, L):
        z = np.exp(2j*np.pi*k/L)
        shift = (z**D-1)*np.mean(z**np.arange(Z))
        kernel = z**h
        total += 8*shift*np.mean(F[:, k, None]*G[None, :, -k]*kernel)
        clean = np.exp(2j*np.pi*(k if k <= L//2 else k-L)*a*m/(q*L))
        cost = np.linalg.norm(clean, ord=2)/q
        assert cost <= 4*np.sqrt(np.log(2*q)/min(k, L-k))
        norms.append(abs(shift)*np.linalg.norm(kernel, ord=2)/q)
    assert abs(total-direct) < 1e-10
    assert abs(direct) <= 2*max(norms)*np.mean(f*f)**.5*np.mean(g*g)**.5
    return float(abs(total-direct))


if __name__ == "__main__":
    rng = np.random.default_rng(547)
    print("scaled endpoint errors", [test_scale(rng, k) for k in (5, 8, 10, 13, 15)])
    print("grid recovery", [grid(rng, q, q//2, q//4) for q in (4, 8, 16, 32)])
