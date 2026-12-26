"""Alternating contraction on a tetrahedron, plus finite mask checks."""
from itertools import permutations, product
from fractions import Fraction as F
import numpy as np


def contractions():
    # Uniform points have identity covariance, rotations realize A_4.
    v = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    perms = [p for p in permutations(range(4))
             if sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4)) % 2 == 0]
    U = np.array([v[list(p)].T @ v/4 for p in perms])
    g = len(U)
    c = U.reshape(g, 9)
    assert np.allclose(c.T @ c / g, np.eye(9)/3)
    x = U @ v[0]
    assert np.allclose(x.T @ x / g, np.eye(3))
    # endpoints of five successive rotations, in evens versus odds order
    ends = np.einsum("eij,djk,ckl,blm,am->acebdi", U, U, U, U, x,
                     optimize=True).reshape(g**3, g**2, 3)
    code = (ends @ v.T).argmax(axis=-1)
    for j in range(4):
        assert np.all((code == j).mean(axis=1) == .25)
        assert np.all((code == j).mean(axis=0) == .25)
    rng = np.random.default_rng(317)
    best = 0
    for case in range(60):
        if case == 0:
            # Pick a single path of representation indices. This saturates
            # the product bound, so an extra dimension penalty would fail.
            a = np.einsum("a,c,e->ace", x[:, 0], U[:, 0, 0], U[:, 0, 0])
            b = np.einsum("b,d->bd", U[:, 0, 0], U[:, 0, 0])
        else:
            a = rng.normal(size=(g, g, g))
            b = rng.normal(size=(g, g))
        a /= np.mean(a*a)**.5
        b /= np.mean(b*b)**.5
        E = np.einsum("ace,eij,ckl,am->ijklm", a, U, U, x, optimize=True)/g**3
        O = np.einsum("bd,djk,blm->jklm", b, U, U, optimize=True)/g**2
        coeff = np.einsum("ijklm,jklm->i", E, O)
        table = a.reshape(-1, 1)*b.reshape(1, -1)
        direct = np.einsum("ij,ijk->k", table, ends)/g**5
        assert np.allclose(direct, coeff)
        assert np.linalg.norm(E) <= 1/3+1e-10
        assert np.linalg.norm(O) <= 1/3+1e-10
        assert np.linalg.norm(coeff) <= 1/9+1e-10
        best = max(best, np.linalg.norm(coeff))
        means = np.array([table[code == j].mean() for j in range(4)])
        assert np.allclose(means, table.mean()+v @ coeff)
    assert abs(best-1/9) < 1e-10
    return best


def quadrature():
    # Positive degree-four rule on S^3. Mix axes with half-sign vectors.
    rule = [(tuple(int(i == j)*s for j in range(4)), F(1, 24))
            for i in range(4) for s in (-1, 1)]
    rule += [(tuple(F(t, 2) for t in x), F(1, 24))
             for x in product((-1, 1), repeat=4)]
    assert sum(p for u, p in rule) == 1
    best = F(1)
    for a in product(range(-2, 3), repeat=4):
        y = [(sum(i*j for i, j in zip(u, a, strict=True))**2, p)
             for u, p in rule]
        avg = sum(t*p for t, p in y)
        assert sum(t*t*p for t, p in y) == 2*avg**2
        loss = sum((t-1)**2*p for t, p in y)
        assert loss >= F(1, 2)
        best = min(best, loss)
    assert best == F(1, 2)
    return best


if __name__ == "__main__":
    print("60 contractions, largest norm", contractions())
    print("625 fourth moment tests, least discrepancy", quadrature())
