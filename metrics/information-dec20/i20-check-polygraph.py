"""Independent spectral and exact cross-moment controls for the graph review."""
from fractions import Fraction as F
from itertools import product, combinations

import numpy as np


def slice_test(m, rho):
    # Under p, X fair, E(Y|X) = beta + rho X. Condition on sum_i s_i X_i = 0.
    beta = 1 / 8
    t = 1 / 1024
    s = np.repeat([1, -1], m // 2)
    d = np.array([[1, rho], [rho, 1-beta**2]])
    v = np.array([1, rho])
    cov = np.kron(np.eye(m), d) + np.kron(
        (np.eye(m)-np.outer(s, s))/(m-1), np.outer(v, v))
    null = np.kron(s, [1, 0])
    assert np.linalg.norm(cov @ null) < 1e-10
    changed = cov.copy()
    wrong = cov.copy()
    delta = np.array([[0, -np.sign(rho)*t], [-np.sign(rho)*t, 0]])
    h = m // 2
    for mat, pairs in [(changed, [(i, i+1) for j in (0, h)
                                  for i in range(j, j+h-1, 2)]),
                       (wrong, [(i, i+h) for i in range(h)])]:
        for i, j in pairs:
            a, b = slice(2*i, 2*i+2), slice(2*j, 2*j+2)
            mat[a, a] += delta
            mat[b, b] += delta
            mat[a, b] += 2*t*np.eye(2)
            mat[b, a] += 2*t*np.eye(2)
    # All allowed quadratic statistics unchanged even for asymmetric blocks.
    assert np.array_equal(changed[:m, m:], cov[:m, m:])
    gap = np.linalg.eigvalsh(changed)[0] / t
    assert gap > .25
    assert null @ wrong @ null < -m*t
    return gap


def corrected_moments():
    # Three independent sites with nonuniform laws on four, two, two signs.
    # Characters divided by the local mass are dual to the physical signs.
    dim = [4, 2, 2]
    words = [list(product([-1, 1], repeat=d)) for d in dim]
    laws = [{w: F(16+sum(w)+2*w[0]*w[1], 16*len(site)) for w in site}
            for site in words]
    coords = [(i, a) for i in range(3) for a in range(dim[i])]
    keys = [(i, a, j, b) for (i, a), (j, b) in combinations(coords, 2) if i != j]
    delta = F(1, 8)
    err = {k: F((-1)**r * (r+1), 10**5) for r, k in enumerate(keys)}
    sums = dict.fromkeys(keys, F(0))
    marg = [dict.fromkeys(site, F(0)) for site in words]
    for z in product(*words):
        mass = [law[w] for law, w in zip(laws, z)]
        adj = sum(err[i, a, j, b]*z[i][a]*z[j][b]
                  / (len(words[i])*mass[i]*len(words[j])*mass[j])
                  for i, a, j, b in keys)
        weight = 1 - (1-delta)*adj/delta
        assert F(1, 2) <= weight <= F(3, 2)
        base = mass[0]*mass[1]*mass[2]
        for i, w in enumerate(z):
            marg[i][w] += base*weight
        for i, a, j, b in keys:
            sums[i, a, j, b] += base*(weight-1)*z[i][a]*z[j][b]
    assert marg == laws
    assert all(delta*sums[k]+(1-delta)*err[k] == 0 for k in keys)
    return len(keys)


if __name__ == "__main__":
    gaps = [slice_test(m, rho) for m in (34, 64, 98, 128)
            for rho in (-.5, -.25, .25, .5)]
    print("balanced slices", len(gaps), "minimum gap / t", min(gaps))
    print("exact repaired moments", corrected_moments())
