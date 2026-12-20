"""Checks for absolute values, reverse projections and cut windows."""
from fractions import Fraction as F
from math import comb
import numpy as np


def coefficient(l):
    m = 4*l+1
    # Independent signed count by number of negative selected/unselected signs.
    signed = sum((-1)**i*comb(2*l, i)*comb(2*l+1, j)*abs(m-2*i-2*j)
                 for i in range(2*l+1) for j in range(2*l+2))
    paired = (-1)**(l-1)*(8+F(4, l))*comb(2*l-2, l-1)
    assert signed == paired
    mass = F(comb(m, 2*l)*signed**2, m*4**m)
    assert (comb(m, 2*l)**2 > 4*2**m) == (m >= 9)
    return float(mass)*m**2.5


def windows(m, gap):
    k = m//(4*gap)
    t = m**3
    n = 2*m*t
    # The spacings include one-bit and maximal gaps with a short last group.
    cuts = [0]
    while cuts[-1] < n:
        cuts.append(min(n, cuts[-1]+1+(len(cuts)-1) % gap))
    c = np.array(cuts)
    assert np.diff(c).max() <= gap
    middle = np.arange(m, n, 2*m)
    lo = np.searchsorted(c, middle-k*gap, side="right")
    hi = np.searchsorted(c, middle+k*gap, side="right")
    assert np.all(hi-lo >= 2*k)
    assert np.all(hi[:-1] <= lo[1:]) and lo[0] > 0 and hi[-1] < len(c)
    return int(min(hi-lo)), 2*k


def correlated():
    # Two m=5 blocks, for finite linear algebra only.
    m, D = 5, 3
    n = 1 << m
    signs = 1-2*((np.arange(n)[:, None] >> np.arange(m)) & 1)
    signed = signs @ signs.T / (n*np.sqrt(m))
    psi = np.abs(signed)
    assert np.linalg.matrix_rank(signed) == m
    assert np.linalg.matrix_rank(psi*psi) == 1+comb(m, 2)
    root = np.einsum("ij,kl->ijkl", psi, psi)
    rng = np.random.default_rng(34)
    mask = np.array([rng.permutation(np.repeat([-1, 1], n//2)) for _ in range(n)])
    # Dependence of the first half of block one on the last half of block two.
    v = root*np.sqrt(1+.9*mask[:, None, None, :])
    assert np.isclose((v**2).sum(), 1) and np.isclose(np.abs(v**2-root**2).sum()/2, .45)
    assert np.linalg.matrix_rank((v**2).sum(axis=(1, 2))) > 1

    def project(j):
        mat = v.reshape(n**j, -1)
        G = mat@mat.T if j == 1 else mat.T@mat
        s, U = np.linalg.eigh(G)
        left = U[:, -D:] if j == 1 else (mat@U[:, -D:])/np.sqrt(s[-D:])
        assert np.allclose(left.T@left, np.eye(D))
        def apply(x):
            return (left@(left.T@x.reshape(mat.shape))).reshape(v.shape)
        return apply, sum(s[:-D])

    first, a = project(1)
    last, b = project(3)
    out = first(last(v))
    err = ((v-out)**2).sum()
    assert err < a+b+1e-10
    change = np.linalg.norm(out-last(first(v)))
    assert change > .001
    for j in (1, 3):
        mat = out.reshape(n**j, -1)
        gram = mat@mat.T if j == 1 else mat.T@mat
        assert np.linalg.eigvalsh(gram)[:-D].max() < 1e-10

    after = np.einsum("ij,ijkl->kl", psi, out)
    assert np.linalg.matrix_rank(after, tol=1e-10) <= D
    cap = np.linalg.svd(psi, compute_uv=False)[:D] @ np.linalg.svd(psi, compute_uv=False)[:D]
    assert (after**2).sum() <= cap*(out**2).sum()+1e-10
    assert abs((psi*after).sum()) <= cap+1e-10
    print("projection difference, squared error, tail sum", change, err, a+b)
    print("overlap and product cap", (root*out).sum(), cap)


if __name__ == "__main__":
    print("scaled level masses", [coefficient(l) for l in (1, 2, 7, 11, 32, 61, 100)])
    print("observed and guaranteed cuts", [windows(*p) for p in ((17, 3), (25, 2), (29, 5))])
    correlated()
