"""Population finite sweeps for the one-sibling amplitude construction."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def exact():
    n = 0
    for s, p, d in product(range(-8, 10), range(9), range(6)):
        t = max(s, d)
        if t == 0 and p:
            continue
        g = F(p*p, t) if t else F(0)
        assert (p-s)**2-d*d <= 2*(p-s)*(g-s)
        n += 1
    print(n, "exact signed descents")
    for length in (10, 100, 1000):
        tv = F(1, length)*(1-F(1, 2**length))
        lower = F(2**(2*length), length**3)
        assert tv <= F(1, length) and lower >= 2**length


def step(P, Q, s, K, B, delta, alpha):
    n = int(np.log2(len(P)))
    C = np.sum(P*(P/Q)**2)
    p = np.sqrt(P)
    G = P/np.maximum(s, delta*np.sqrt(Q))
    assert (p-s) @ (G-s) >= ((p-s) @ (p-s)-delta**2)/2-1e-12
    Y = (1-alpha)*s+alpha*G
    v = np.ones((1, 1))
    count = changed = 0
    lost = pair = bound = 0
    for t in reversed(range(n)):
        v = np.kron(np.eye(2), v)
        k = v.shape[1]
        m = 2**t
        Pm = P.reshape(m, -1)
        Qm = Q.reshape(m, -1)
        pi = Pm.sum(axis=1)
        rho = Qm.sum(axis=1)
        d = pi/rho
        pcond = np.divide(Pm, pi[:, None], out=np.zeros_like(Pm), where=pi[:, None] > 0)
        z = v[None, :, :]/np.sqrt((Qm/rho[:, None])[:, :, None])
        lengths = np.linalg.norm(z, axis=2)
        factor = B/np.maximum(B, lengths)
        count += np.sum(factor < 1)
        a = (np.sqrt(Q)/np.maximum(s, delta*np.sqrt(Q))).reshape(m, -1)
        j = z*(a*factor)[:, :, None]
        f = np.einsum('uw,uwk->uk', pcond, j)
        J = f.T @ (pi[:, None]*f)
        # Independent draws given each prefix, explicitly summed.
        independent = np.zeros_like(J)
        for u in range(m):
            independent += pi[u]*j[u].T @ np.outer(pcond[u], pcond[u]) @ j[u]
        assert np.allclose(independent, J)
        reused = np.einsum('uw,uwk,uwl->kl', Pm, j, j)
        changed += np.linalg.norm(reused-J) > 1e-7
        Z = G.reshape(m, -1) @ v
        Zb = (G.reshape(m, -1)*factor) @ v
        assert np.allclose(Zb, np.sqrt(rho)[:, None]*d[:, None]*f)
        assert np.linalg.norm(Z-Zb)**2 <= C**(2/3)*(k/B**2)**(1/3)/delta**2+1e-9
        assert np.trace(J) <= B**(2/3)*C**(1/3)/delta**2+1e-9
        H = 1.5
        assert np.linalg.eigvalsh(Zb.T @ Zb-H*J).max() <= C/H/delta**2+1e-9
        S = s.reshape(m, -1) @ v
        if t:
            vectors = np.linalg.eigh(J+S.T @ S)[1]
            discarded = v @ vectors[:, :-K]
            v = v @ vectors[:, -K:]
            if discarded.size:
                flat = Y.reshape(m, -1) @ discarded @ discarded.T
                lost += (flat*flat).sum()
                pair += flat.ravel() @ p
                singular = np.linalg.svd(p.reshape(m, -1), compute_uv=False)
                bound += (np.linalg.norm(flat, ord=2)*singular[:2].sum()
                          + np.linalg.norm(flat)*np.linalg.norm(singular[2:]))
        else:
            new = v @ ((1-alpha)*S+alpha*f).ravel()
            projected = v @ (v.T @ Y)
    assert abs((projected-p) @ (projected-p)-(Y-p) @ (Y-p)+lost-2*pair) < 1e-8
    assert abs(pair) <= bound+1e-8
    return new, count, changed


def run():
    rng = np.random.default_rng(891)
    clips = differences = 0
    for n in (4, 5, 6, 7):
        Q = rng.uniform(0.1, 2, size=2**n)
        Q /= Q.sum()
        P = Q*rng.uniform(0.2, 1.8, size=len(Q))
        P[:(len(Q)//4)] = 0
        P /= P.sum()
        for K in (1, 2, 3):
            s = rng.normal(size=len(Q))/np.sqrt(len(Q))
            for _ in range(5):
                s, c, g = step(P, Q, s, K, 2.5, 0.15, 0.04)
                clips += c
                differences += g
    print("60 limited sweeps;", clips, "truncations;", differences, "reuse differences")
    assert clips and differences
    # Direct population illustration with full retained spaces.
    P = np.array([1 + 0.6*(-1)**sum(x) for x in product(range(2), repeat=5)])/32
    Q = np.ones(32)/32
    s = np.zeros(32)
    for _ in range(80):
        s, _, _ = step(P, Q, s, 32, 100, 0.25, 0.2)
    err = np.linalg.norm(s-np.sqrt(P))
    assert err < 1e-10
    print("full width parity amplitude error", err)


if __name__ == "__main__":
    exact()
    run()
