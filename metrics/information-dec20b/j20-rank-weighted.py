"""Diagnostics for the adaptive projection. Small examples use larger feasible steps."""
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(20)
grams = shifts = normalizations = 0
for n in range(2, 14):
    for rank in range(1, n+1):
        m = 2*n
        rot, _ = np.linalg.qr(rng.normal(size=(n, n)))
        R = np.zeros((n, m))
        R[:rank] = rng.normal(size=(rank, m))
        true = rot @ R
        lam = .01
        inv = np.linalg.inv(R @ R.T + lam*np.eye(n))
        A = true @ R.T @ inv
        val, axes = np.linalg.eigh(np.eye(n)-A @ A.T)
        residual = (axes*np.sqrt(np.maximum(val, 0))) @ axes.T
        embed = np.vstack([A.T, residual])
        assert np.allclose(embed.T @ embed, np.eye(n), atol=1.e-9)
        zero = np.vstack([R, np.zeros_like(R)])
        assert np.linalg.norm(embed @ true-zero, ord=2)**2 <= 2*lam+1.e-9
        X = rng.normal(size=(n, 5))
        B = rng.normal(size=(n, 5))
        J = embed @ X-np.vstack([B, np.zeros_like(B)])
        cross = B.T @ inv @ R @ (true.T @ X)
        gram = X.T @ X+B.T @ B-cross-cross.T
        assert np.allclose(J.T @ J, gram, atol=1.e-9)
        grams += 1


def instance(k):
    """Two cells with rare error aligned to a row whose common value is small."""
    t = 2.**(-k)
    mu = np.array([1-t, t])
    estimated = np.array([np.sqrt(t), 1.])
    truth = np.array([np.sqrt(t), 0.])
    diff = truth-estimated
    e = mu @ abs(diff)
    d = abs(diff)/e
    w = np.ones(2)
    before = None
    for j in range(200):
        phi = estimated / np.sqrt((mu/w) @ (estimated**2))
        T = phi/w
        J = diff @ (mu*T)
        error = mu @ abs(truth-(truth @ (mu*T))*phi)
        if not j:
            before = error/e
        assert mu @ (T*T) <= 4+1.e-10 and mu @ abs(phi) <= 1+1.e-10
        if abs(J) <= 40*e:
            assert error <= 61*e and before > 100
            return before, error/e, j
        h = np.sign(J)*phi
        assert np.isclose(mu @ (diff*h/w), abs(J))
        rate = 1/8
        wn = (1-rate)*w+rate*(1+abs(h))/4
        assert wn.min() >= .25 and mu @ wn <= 1+1.e-10
        assert (mu*d) @ np.log(wn/w) >= rate
        w = wn
    raise AssertionError("weight progress lost")


largest = 0
for k in range(16, 81):
    first, last, j = instance(k)
    largest = max(largest, first)
    shifts += j

# A true small positive density ratio, an arbitrary erroneous numerator and clipped quotient.
for k in range(1, 513):
    z = F(1, 2**k)
    for q in (F(1, 1024), 2*z, F(1)):
        for sign in (-1, 1):
            true = F(3, 2)
            measured = sign*F(3, 8)
            result = max(-2, min(2, measured/q))
            assert z*abs(result-true) <= abs(measured-z*true)+6*abs(q-z)
            normalizations += 1
print("aligned Grams", grams, "updates", shifts, "max ordinary factor", largest,
      "normalizations", normalizations)
