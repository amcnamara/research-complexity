"""Numerical checks for the fixed-cap polynomial threshold. Python 3.13 + NumPy."""
from itertools import product
import numpy as np


def matrix_power(A, p):
    e, v = np.linalg.eigh(A)
    assert e.min() > -1e-12
    return (v * np.maximum(e, 0)**p) @ v.T


def shannon(p):
    return -p @ np.log(p)


def table(rho):
    return (1 + rho*np.array([1, -1, -1, 1]))/4


def balanced_groups():
    # Valid pair source: each group has uniformly balanced first signs.
    # Independent flips of mean rho produce the second signs.
    scores = []
    wrong = []
    for rho, groups, r in product([.4, -.65, .85], [2, 3], [4, 8, 12]):
        n = r*groups
        J = np.arctanh(rho)
        a = .95*abs(J)
        t = (1-abs(rho))*.01
        lam = t/10000
        sig = np.sign(rho)
        C = np.kron(np.eye(groups), (r*np.eye(r)-np.ones((r, r)))/(r-1))
        P = np.kron(np.eye(n), [[1, rho], [rho, 1]])
        E = np.kron(C-np.eye(n), [[1, rho], [rho, rho*rho]])
        S = P+E
        assert np.count_nonzero(np.abs(np.linalg.eigvalsh(S)) < 1e-10) == groups
        change = -sig*t*np.array([[0, 1], [1, 0]])
        D = P + np.kron(np.eye(n), change)
        target = (1-lam)*(S + np.kron(C, change)) + lam*D
        assert np.linalg.eigvalsh(target).min() > 0
        # Adversarial cross score, respecting every distinct coefficient cap.
        worst_loss = a*np.abs(target-D-E).sum()/2
        gain = n*(shannon(table(rho-sig*t))-shannon(table(rho)))
        assert gain > worst_loss
        scores.append((gain-worst_loss)/(n*t))
        incorrect = (n*np.eye(n)-np.ones((n, n)))/(n-1)
        broken = (1-lam)*(S + np.kron(incorrect, change)) + lam*D
        wrong.append(np.linalg.eigvalsh(broken).min())
        assert wrong[-1] < -1e-8
    print(len(scores), "balanced tests, minimum surplus/(nt)", min(scores),
          "largest incorrect minimum eigenvalue", max(wrong))


def clipping():
    # Small nonuniform table. Exhaust all inputs and outputs of the update.
    n = 4
    p = np.array([.13, .19, .24, .44])
    delta = .2
    alphabet = np.array(list(product([-1, 1], repeat=2)), dtype=float)
    centered = alphabet-p@alphabet
    W = centered @ matrix_power((centered.T*p) @ centered, -.5)
    b = delta/(8*np.linalg.norm(W, axis=1).max())
    indices = np.array(list(product(range(4), repeat=n)))
    words = W[indices].reshape(-1, 2*n)
    mass = p[indices].prod(axis=1)
    off = np.kron(1-np.eye(n), np.ones((2, 2)))
    for scale in [.001, .01, .1, .4, 1.]:
        T = np.kron((1+scale/(n-1))*np.eye(n)-scale*np.ones((n, n))/(n-1),
                    np.eye(2))
        L = np.eye(2*n)-matrix_power(T, .5)
        Y = words@L.T
        G = np.clip(Y, -b, b)
        G -= mass@G
        H = Y-G
        V = (1-delta)*(words-G)
        transitions = np.ones((len(words), len(words)))
        for i in range(n):
            replacement = p*(1-(1-delta)/delta*(G[:, 2*i:2*i+2]@W.T))
            assert np.min(replacement/p) >= .5
            conditional = (1-delta)*np.eye(4)[indices[:, i]]+delta*replacement
            assert np.allclose(mass@conditional, p)
            transitions *= conditional[:, indices[:, i]]
        assert np.allclose(transitions@words, V)
        out = mass@transitions
        assert n*shannon(p)-shannon(out) <= n*delta*np.log(1.5)+1e-10
        cov = (words.T*out)@words
        assert np.allclose(cov*off, ((V.T*mass)@V)*off)
        err2 = mass@(H**2).sum(axis=1)
        assert err2 <= mass@(Y**4).sum(axis=1)/b**2+1e-10
        error = np.linalg.norm((cov-(1-delta)**2*T)*off)
        bound = (1-delta)**2*(2*np.sqrt(np.linalg.norm(T, 2)*err2)+err2)
        assert error <= bound + 1e-10
    print("5 scales x", len(words)**2, "input-output probabilities")


if __name__ == "__main__":
    balanced_groups()
    clipping()
