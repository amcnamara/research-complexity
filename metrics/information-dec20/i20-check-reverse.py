"""Check rare independent continuations and the direct target discard bound."""
from fractions import Fraction as F

import numpy as np


def rare():
    # Under Q the last bit W has probability tau of one. Middle equals W.
    # First equals one on W=1 and has conditional probability delta otherwise.
    # At cut 2 use coordinate 10 with the full prefix identity frame.
    for k in (32, 512, 2048):
        delta, tau = F(1, 2**k), F(1, 2**(k+3))
        spike = 1/delta
        p = (1-tau)*delta**2
        assert p*spike == (1-tau)*delta
        assert p*spike**2 == 1-tau
        # If one incorrectly reuses a single continuation, both fail.
        same = (1-tau)*delta
        assert same*spike == 1-tau
        assert same*spike**2 > 2**(k-1)
    print("rare dyadic laws through exponent", k)


def check(n, width, rank):
    # Complementary memories in two halves. Many exact zeros and ties.
    x = np.arange(2**n)
    keep = (1 << (n//2))-1
    psi = ((x & keep) == (x >> (n//2))).astype(float)
    psi += .3*(x == 0)
    psi /= np.linalg.norm(psi)
    xi = np.sqrt(.97*psi**2 + .03*(x == keep))
    U = np.ones((1, 1))
    head = noise = tails = direct = signal = 0.
    for t in range(1, n+1):
        V = np.kron(U, np.eye(2))
        A = psi.reshape(2**t, -1)
        B = xi.reshape(A.shape)
        gram = (V.T @ B) @ (V.T @ B).T
        _, vectors = np.linalg.eigh(gram)
        U = V @ vectors[:, ::-1][:, :width if t < n else 1]
        T = np.linalg.svd(A, full_matrices=False)[2][:rank, :].T

        def drop(X):
            return V @ (V.T @ X) - U @ (U.T @ X)

        h = np.linalg.norm(drop(A) @ T)**2
        noise += np.linalg.norm(drop(A-B))**2
        tails += np.linalg.norm(A - A @ T @ T.T)**2
        signal += rank*np.linalg.norm(drop(B), ord=2)**2
        head += h
        direct += np.linalg.norm(drop(A))**2
        assert head <= (np.sqrt(signal)+np.sqrt(noise))**2 + 1e-12
        assert direct <= head+tails+1e-12
    assert abs(direct + (U[:, 0] @ psi)**2 - 1) < 1e-12
    assert noise <= np.linalg.norm(psi-xi)**2+1e-12
    assert np.abs(psi**2-U[:, 0]**2).sum()**2/4 <= direct+1e-12
    return direct


if __name__ == "__main__":
    rare()
    out = [check(n, w, d) for n in [4, 6, 8] for w in [1, 3, 8] for d in [1, 2, 5]]
    print(len(out), "target discard checks, max", max(out))
