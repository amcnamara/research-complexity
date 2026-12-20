"""Adverse controls for the fixed-TV purification check. Python 3.13, NumPy."""
from itertools import product

import numpy as np


def packed_paths(k):
    """The discarded words pack pairwise as 1 and i, exactly real orthogonal."""
    n = 2**k
    eye = np.eye(n // 2, dtype=complex)
    packed = np.array([eye[w // 2] * (1j if w % 2 else 1) for w in range(n)])
    assert np.array_equal((packed @ packed.conj().T).real, np.eye(n))
    # Choose an input coordinate path at each site, discard bits arbitrary.
    surviving = []
    for pattern in product(range(2), repeat=k):
        edges = [(v if i else 0, v if i < k - 1 else 0)
                 for i, v in enumerate(pattern)]
        if all(u[1] == v[0] for u, v in zip(edges, edges[1:])):
            surviving.append(pattern)
    assert surviving == [(0,) * k, (1,) * k]
    # Coherent residuals in direction of the selected sum. Include the
    # first k for which even the coarse cross-error implies full rank.
    scale = 1 << (k * k // 2)
    t = n / scale
    worst = 0
    for i, j in product(range(n), repeat=2):
        u = packed[i] + packed[j]
        target = 2 + 2 * (i == j)
        assert np.vdot(u, u).real == target
        for sign in (-1, 1):
            v = u * (1 + sign * (n - 2) / (scale * np.sqrt(target)))
            error = abs(np.vdot(v, v).real - target)
            assert error <= 9 * t
            worst = max(worst, error)
    if k >= 6:
        assert 6 * t * n < 1
    return n*n, worst


def quat(a, b):
    x, y, z, t = a
    u, v, w, r = b
    return (x*u-y*v-z*w-t*r, x*v+y*u+z*r-t*w, x*w-y*r+z*u+t*v, x*r+y*w-z*v+t*u)


def norm2(a):
    return sum(x*x for x in a)


def trial(rng, rank, n=6):
    def sample(shape):
        return rng.normal(size=shape) + 1j * rng.normal(size=shape)

    # Moving low-rank A, including complex vectors outside its image.
    x, y = sample((2, n, rank))
    a = sample(n)
    eye = np.eye(n)
    lam = 0.2
    A = x @ x.conj().T
    deriv = y @ x.conj().T + x @ y.conj().T
    z = (A + lam * eye) @ a / lam
    d = np.linalg.solve(A + lam * eye, deriv @ a)
    vals = []
    for h in (0.002, 0.001):
        s = np.sin(h)
        gaps, penalty = [], []
        for sign in (-1, 1):
            b = a - sign*s*d
            X = x*np.cos(h) + sign*s*y
            H = X @ X.conj().T + lam*eye
            opt = np.linalg.solve(H, lam*z)
            gap = np.vdot(b-opt, H @ (b-opt)).real
            gaps.append(gap)
            penalty.append(lam*np.linalg.norm(z-b)**2)
            exact = np.vdot(z, lam*(z-opt)).real
            cost = np.linalg.norm(X.conj().T @ b)**2 + penalty[-1]
            np.testing.assert_allclose(cost, exact+gap, rtol=2e-11)
        ref = lam*(np.linalg.norm(z-a)**2 + s*s*np.linalg.norm(d)**2)
        np.testing.assert_allclose(sum(penalty)/2, ref, rtol=1e-12)
        vals.append(sum(gaps))
    return vals[0]/vals[1]


if __name__ == "__main__":
    print("pairs and coherent displacement in squared norm", [packed_paths(k) for k in range(2, 8)])
    cases = list(product((-1, 0, 1), repeat=4))
    for a, b in product(cases, repeat=2):
        assert norm2(quat(a, b)) == norm2(a)*norm2(b)
    print("quaternion controls", len(cases)**2)
    rng = np.random.default_rng(20122026)
    ratios = [trial(rng, rank) for rank in range(1, 7) for _ in range(32)]
    print("gap ratios on halving step", len(ratios), min(ratios), max(ratios))
    assert min(ratios) > 15 and max(ratios) < 17
