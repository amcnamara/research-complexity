"""A single record before any index versus a query-specific record.

All counting, conditional probabilities and score tests are exact.
The separate spectral comparison uses numerical linear algebra.
"""
from fractions import Fraction
import numpy as np


weights = [2, 1, 1, 2]
offset = [0, -1, -1, 0]


def volumes(n):
    out = [1]
    for _ in range(n):
        prev, out = out, [0]*(len(out)+3)
        for u, a in enumerate(prev):
            for d, b in enumerate(weights):
                out[u+d] += a*b
    assert sum(out) == 6**n
    return out


def score(s, d):
    return offset[d]-2*s*d


def kernel(s, d):
    return score(s, d)-d*d


def logtest(s):
    return -4*max(abs(score(s, d)) for d in range(4))


def one_record(n):
    m = n//2
    pinned, free, other = volumes(n-m), volumes(m), volumes(m-1)
    mid = 3*n//2
    # Shift the entire unnormalized law by mid^2 bits to obtain integers.
    mass = [0]*(2*mid+1)
    bias = 0
    for t, vol in enumerate(free):
        raw = [w*other[t-d] if 0 <= t-d < len(other) else 0
               for d, w in enumerate(weights)]
        assert sum(raw) == vol
        # 12 * vol * TV at the random query, conditional on pins and total.
        deviation = sum(abs(6*r-vol*w) for r, w in zip(raw, weights))
        for j, v in enumerate(pinned):
            s = j+t-mid
            mult = v << (mid**2-s**2)
            mass[j+t] += mult*vol
            bias += mult*deviation
    z = sum(mass)
    assert z*(3*n+1) >= 6**n << (mid**2)
    # Given a record naming the tested digit, conditional TV is 1-v(d).
    assert min(6-w for w in weights) == 4
    # Compose the translations in both orders on every level.
    for s in range(-mid, mid+1):
        for a, b in [(1, 2), (2, 1)]:
            assert kernel(s, a)+kernel(s+a, b) == kernel(s, 3)-2
            assert kernel(s, a)+kernel(s+a, b)+logtest(s+3) <= 10
    # Test the conditional change of measure by enumerating all exteriors
    # and applying the translated observable to each base-letter fiber.
    env = volumes(n-1)
    for d in (1, 2, 3):
        lhs = rhs = 0
        scale = mid**2+32*(mid+1)
        for j, v in enumerate(env):
            s = j-mid
            lhs += v*weights[d] << (scale-(s+d)**2+logtest(s+d))
            rhs += v*weights[0] << (scale-s**2+kernel(s, d)+logtest(s+d))
        assert lhs == rhs
    tv = Fraction(bias, 12*z)
    assert 0 < tv < Fraction(2, 3)
    print(n, "pairs, pre-index TV", float(tv), "late record TV >= 2/3")
    return tv


def absolute(a):
    s, u = np.linalg.eigh(a)
    return (u*abs(s)) @ u.T


def root(a):
    s, u = np.linalg.eigh(a)
    assert s.min() > -1e-8
    return (u*np.sqrt(s.clip(min=0))) @ u.T


def spectral():
    rng = np.random.default_rng(20261220)
    for k in [16, 32, 64]:
        for _ in range(8):
            u, _ = np.linalg.qr(rng.standard_normal((2*k, 4)))
            # One localized positive direction and noncommuting low modes.
            u[:, 0] = 0
            u[0, 0] = 1
            u, _ = np.linalg.qr(u)
            h = (u*[k, k/5, -k/3, -k/4]) @ u.T
            full = absolute(h)
            keep = np.repeat(full.diagonal().reshape(k, 2).max(1) <= 4, 2)
            assert not keep[0]
            # Restrict the absolute value *before* selecting eigenvectors.
            w, g = [x[keep][:, keep] for x in [full, h]]
            vals, basis = np.linalg.eigh(w)
            cutoff = k**.5
            p = basis[:, vals > cutoff] @ basis[:, vals > cutoff].T
            assert max(p.diagonal()) <= 4/cutoff+1e-8
            budget = np.trace(w)-np.trace(p@w)
            err = np.linalg.svd(g-p@g@p, compute_uv=False).sum()
            assert err <= 2*np.sqrt(max(budget, 0)*np.trace(w))+1e-6
            # Singular common matrix and small noncommuting positive error.
            z = rng.standard_normal(len(g))
            f = np.outer(z, z)/(z@z)
            x, y = root(w+f), root(w)
            assert ((x-y)**2).sum() <= np.trace(f)+1e-6
            # Pick the extremal signed split *after* deleting extra pairs.
            signs = rng.choice([-1., 0., 1.], len(g)//2)
            c = np.kron(np.diag(signs), [[0., 1.], [1., 0.]])
            lam, vec = np.linalg.eigh(x@c@x)
            diff = x@(vec*np.sign(lam))@vec.T@x
            cost = np.trace(c@diff)
            assert abs(cost-abs(lam).sum()) < 1e-7
            baseline = np.linalg.svd(y@c@y, compute_uv=False).sum()
            assert cost <= baseline+np.sqrt(np.trace(f))*(
                np.linalg.norm(x)+np.linalg.norm(y))+1e-6
    print("24 floating spectral deletion and adaptive split checks")


if __name__ == "__main__":
    distances = [one_record(k) for k in (8, 32, 128, 256)]
    assert all(a > b for a, b in zip(distances, distances[1:]))
    spectral()
