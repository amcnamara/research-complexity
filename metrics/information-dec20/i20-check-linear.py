"""Signed high-match tails and a mixed complex filter with off-support loss."""
from itertools import product
from math import comb
import numpy as np


def coefficients(n, k):
    # On mismatches, the jth Walsh coefficient is a signed hypergeometric sum.
    full, trim = [], []
    for j in range(n+1):
        terms = []
        for errors in range(n+1):
            mult = sum((-1)**t*comb(j, t)*comb(n-j, errors-t)
                       for t in range(errors+1))
            terms.append(mult*(n-errors)**k)
        full.append(sum(terms))
        trim.append(sum(terms[:n//32+1]))
    assert min(full) >= 0 and not any(full[k+1:])
    assert sum(comb(n, j)*x for j, x in enumerate(full)) == 2**n*n**k
    assert max(map(abs, trim)) <= sum(comb(n, j) for j in range(n//32+1))*n**k
    return sum(x < 0 for x in trim)


def filter_test(n):
    m = 4
    side = list(product(product(range(m), repeat=n), product(range(1, m), repeat=n),
                        product((-1, 1), repeat=n)))
    d = len(side)
    x, s, b = np.array(side).transpose(1, 0, 2)
    a = np.sqrt(1-.5*np.cos((x[:, None]-x)*np.pi/2).mean(axis=2))
    sign = np.array([1, -1, -1, 1])
    frac = (sign[x[:, None] & s] == b).mean(axis=2)
    hit = (frac == 1).astype(float)
    psi = a*(1+hit+hit.T)
    state = np.vstack((psi, np.zeros(d))) / np.linalg.norm(psi)
    P = abs(state)**2
    rng = np.random.default_rng(n)
    # A degenerate subspace with support extending into an unused basis vector.
    V = rng.normal(size=(d+1, 7))+1j*rng.normal(size=(d+1, 7))
    V[-1] *= np.sqrt(d)
    V, _ = np.linalg.qr(V)
    t = 1/(d+1)
    act = lambda z: V@(V.conj().T@z)
    success = (1-t)*abs(act(state))**2+t*P
    assert success[-1].sum() > 0
    loss = 1-success.sum()
    slack = np.maximum(P-success, 0)
    Q = success+loss*slack/slack.sum()
    assert abs(Q.sum()-1) < 1e-12 and np.all(Q >= success)
    assert abs(.5*np.abs(Q-P).sum()-np.maximum(success-P, 0).sum()) < 1e-12
    # Filter average in the linear term, independent of squared success.
    apply = lambda z: (1-t)*V[:-1]@(V[:-1].conj().T@z)+t*z
    chi = np.array(list(product((-1, 1), repeat=n)))
    for test, f in [(frac**2, ((chi == 1).mean(axis=1))**2), (hit, (chi == 1).all(axis=1))]:
        direct = (test*apply(hit)).mean()
        total = 0
        for mask in product(range(1, m), repeat=n):
            for j in product((0, 1), repeat=n):
                v = (sign[x & mask]**j).prod(axis=1)
                coeff = ((chi**j).prod(axis=1)*f).mean()
                total += coeff*np.vdot(v, apply(v))/d
        total /= (2*(m-1))**n
        assert abs(total-direct) < 1e-12
    print("side", d, "mean trace", 7*(1-t)+1, "loss", loss,
          "best completion TV", .5*np.abs(Q-P).sum())


if __name__ == "__main__":
    print("negative tail coefficients", sum(coefficients(n, 3) for n in (32, 33, 64, 96)))
    for length in (1, 2):
        filter_test(length)
