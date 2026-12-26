"""Finite SO(5) checks for endpoint transport through revealed spacers."""
from fractions import Fraction as F
import numpy as np

from incidence import special, transpose


def character_check(rng):
    angles = np.vstack((rng.uniform(-np.pi, np.pi, size=(200, 2)),
                        [[0, 0], [0, np.pi], [np.pi, np.pi], [1e-6, 2e-6],
                         [0.8, 0.8], [np.pi-1e-7, np.pi]]))
    j = np.arange(41)
    order = np.argsort(abs(angles), axis=1)
    b, a = np.take_along_axis(angles, order, axis=1).T
    # The character of symmetric tensors minus the trace part.
    freq = np.stack([np.zeros_like(a), a, -a, b, -b], axis=1)
    coef = np.zeros((len(a), len(j)), complex)
    coef[:, 0] = 1
    coef[:, 2] = -1
    for root in np.exp(1j*freq).T:
        for n in range(1, len(j)):
            coef[:, n] += coef[:, n-1]*root
    # The two factors after using the Dirichlet sum on the bigger angle.
    dim = (2*j+3)*(j+1)*(j+2)/6
    dist = np.sqrt(4*(2-np.cos(a)-np.cos(b)))
    for ang, beta, chi, delta in zip(a, b, coef, dist):
        d = np.array([sum(np.cos(np.arange(-n, n+1)*ang)) for n in j])
        s = np.array([sum(np.cos(np.arange(-n, n+1, 2)*beta)) for n in j])
        assert max(abs(np.convolve(d, s)[:len(j)]-chi)) < 1e-7
        assert np.max((2*j+3)*abs(chi)*delta/dim) <= 12+1e-7
        assert np.max(abs(chi)/dim) <= 1+1e-9
    print("character checks", len(a)*len(j))


def apply_rotation(g, state, degree):
    if degree == 1:
        return np.einsum("nij,nj->ni", g, state)
    return g @ state @ transpose(g)


def evaluate(state, degree):
    return np.sqrt(5)*state[:, 0] if degree == 1 else np.sqrt(14*5/4)*state[:, 0, 0]


def contraction(rng, n=20000):
    # Y_2(x) = sqrt(14*5/4) times the traceless part of the projector.
    e = np.eye(5)[0]
    states = [np.broadcast_to(np.sqrt(5)*e, (n, 5)),
              np.broadcast_to(np.sqrt(14*5/4)*(np.outer(e, e)-np.eye(5)/5),
                              (n, 5, 5))]
    expected = np.array([5., 14.])
    probs = np.array([0.5, 0.25, 0.25])
    for i in range(4):
        gap = special(rng, n)
        states = [apply_rotation(gap, x, d) for d, x in enumerate(states, 1)]
        if i == 3:
            break
        candidates = special(rng, 3)
        products = transpose(candidates)[:, None] @ candidates[None, :]
        tr = np.trace(products, axis1=-2, axis2=-1)
        tr2 = np.trace(products @ products, axis1=-2, axis2=-1)
        expected *= [probs @ tr @ probs/5, probs @ ((tr**2+tr2)/2-1) @ probs/14]
        for d, x in enumerate(states, 1):
            states[d-1] = sum(w*apply_rotation(np.broadcast_to(g, gap.shape), x, d)
                              for w, g in zip(probs, candidates))
    z = np.array([evaluate(x, d) for d, x in enumerate(states, 1)])
    g = z @ z.T / n
    assert np.max(abs(g/np.sqrt(np.outer(expected, expected))-np.eye(2))) < .055
    print("revealed spacers, observed and predicted diagonal", np.diag(g), expected)
    print("mixed inner product", g[0, 1])


def kernels():
    t = np.arange(1, 40001)*np.pi/40001
    last = 1.
    for n in (8, 16, 32, 64, 128):
        w = np.sin(t)**3*(np.sin((n+1)*t/2)/np.sin(t/2))**6
        m = w @ t / w.sum()
        assert m < last and n*m < 5
        last = m
    assert F(12499, 499**2) < F(51, 1000)
    print("last scaled kernel first moment", n*m)


if __name__ == "__main__":
    rng = np.random.default_rng(247)
    character_check(rng)
    contraction(rng)
    kernels()
