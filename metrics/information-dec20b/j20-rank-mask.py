"""Stress adaptive exclusions and prefix weights with exact finite enumerations."""
from fractions import Fraction as F
import numpy as np


def rare():
    for n in (8, 16, 64, 256, 4096):
        e = F(1, 2**n)
        assert sum(p**2/(p*p) for p in (e, 1-e)) == 2
        assert sum(p**3/(p*p)**2 for p in (e, 1-e)) > 2**n
        # If the same rare diagonal is dropped in every sweep, the global
        # second-moment charge of that word is one and the naive charge is T.
        assert e**2 / (e*e) == 1
    print("five exact rare diagonals through 2^-4096")


def sweep(P, Q, width, steps, cap):
    n = int(np.log2(len(P)))
    C = np.dot(P, P/Q)
    delta, alpha = 0.2, 0.05
    old = np.zeros(len(P), dtype=bool)
    s = np.zeros(len(P))
    p = np.sqrt(P)
    energy = naive = discount = 0.
    changed = high = 0
    for _ in range(steps):
        new = old.copy()
        v = np.ones((1, 1))
        denom = np.maximum(s, delta*np.sqrt(Q))
        G = P*(~old)/denom
        Y = (1-alpha)*s+alpha*G
        assert 2*(p-s) @ (G-s) >= (p-s) @ (p-s)-delta**2-P[old].sum()-1e-8

        visited = np.zeros_like(old)
        for t in reversed(range(n)):
            v = np.kron(np.eye(2), v)
            rows = 2**t
            rho = Q.reshape(rows, -1).sum(axis=1)
            pi = P.reshape(rows, -1).sum(axis=1)
            d = pi/rho
            cond = Q.reshape(rows, -1)/rho[:, None]
            z = v[None, :, :]/np.sqrt(cond[:, :, None])
            A = np.linalg.norm(z, axis=2).ravel() > cap
            visited |= A
            new |= A
            obs = (np.sqrt(Q)/denom*(~(old | A))).reshape(rows, -1, 1)*z
            paired = np.einsum('ijk,ij->ik', obs, P.reshape(rows, -1))/pi[:, None]
            J = paired.T @ (pi[:, None]*paired)
            assert np.trace(J) <= cap*np.sqrt(C)/delta**2+1e-8
            Zb = (G*(~A)).reshape(rows, -1) @ v
            assert np.allclose(Zb, np.sqrt(rho)[:, None]*d[:, None]*paired)
            Z = G.reshape(rows, -1) @ v
            assert np.linalg.norm(Z-Zb)**2 <= np.sum(G[A]**2)+1e-8
            S = s.reshape(rows, -1) @ v
            if t == 0:
                s = v @ ((1-alpha)*S[0]+alpha*paired[0])
                continue
            eig, basis = np.linalg.eigh(S.T @ S+J)
            discarded = basis[:, :-width]
            v = v @ basis[:, -width:]
            if not discarded.size:
                continue
            lo = d <= 1.25
            high += (~lo).sum()
            assert np.linalg.norm(Zb[lo] @ discarded, ord=2)**2 <= (
                1.25*eig[-width-1]+1e-8)
            assert (p.reshape(rows, -1)[~lo]**2).sum() <= C/1.25+1e-8

        charge = np.sum((P[~old & new]**2)/Q[~old & new])
        energy += charge
        naive += np.sum(P[visited]**2/Q[visited])
        changed += int(charge > 1e-12)
        discount = (1-alpha)*discount+alpha*np.sqrt(charge)
        assert energy <= C+1e-8 and discount**2 <= alpha*energy+1e-8
        old = new
    assert old.any() and naive > energy and high
    return changed, energy, naive, high


def runs():
    gen = np.random.default_rng(47924)
    r = []
    for m in (8, 16, 32):
        for rank in (2, 4, 6):
            left = gen.random((m, rank))**4
            right = gen.random((rank, m))**4
            P = left @ right
            P /= P.sum()
            Q = np.outer(P.sum(axis=1), P.sum(axis=0))
            assert np.sum(P**2/Q) <= rank
            r.append(sweep(P.ravel(), Q.ravel(), 3, 12, 5))
    count, energy, naive, high = np.array(r).sum(axis=0)
    print(len(r), "couplings;", int(count), "nonempty new masks;", int(high), "high rows")
    print("total fresh vs repeated charges", energy, naive)


if __name__ == "__main__":
    rare()
    runs()
