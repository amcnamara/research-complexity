"""Local checks for windows.md, response.md and tails.md. Python 3.13 + NumPy."""
from fractions import Fraction as F
from itertools import product
from math import comb
import numpy as np


def empirical():
    # One genuinely impossible symbol. No product assumption for Q.
    n = 7
    t = F(1, 6)
    p = (F(1, 2), F(1, 2), F(0))
    accepted = [0, 0, 0]
    hist = [0, 0, 0]
    for x in product(range(3), repeat=n):
        for a, prob in enumerate(p):
            count = 0
            for i, val in enumerate(x):
                if val != a:
                    continue
                z = x[:i]+x[i+1:]
                if all(abs(F(z.count(b), n)-p[b]) <= 2*t for b in range(3)):
                    count += 1
            assert F(count, n) <= prob+3*t
            if all(abs(F(x.count(b), n)-p[b]) <= t for b in range(3)):
                assert count == x.count(a)
            accepted[a] += count
            hist[a] = max(hist[a], count)
    assert hist[-1] > 0
    return 3**n, accepted, hist


def slot(a, x, b):
    d = len(x)
    x = x.copy()
    y = np.zeros_like(x)
    bits = np.minimum((np.abs(a)*2**b).astype(int), (1 << b)-1)
    for j in range(b):
        y /= 2
        for row in range(d):
            for col in range(d):
                digit = ((bits[row, col] >> j) & 1) * np.sign(a[row, col])
                for sign in [(1., -1.), (1., 1.), (-1., -1.)][int(digit)]:
                    y[0] += sign*x[0]/4
                x = np.roll(x, -1)
            y = np.roll(y, -1)
    return y


def gates(rng):
    d = 5
    for _ in range(16):
        g = [np.linalg.qr(rng.normal(size=(d, d)))[0] for _ in range(5)]
        y = np.eye(d)[0]
        for a in g:
            y = a @ y
        for h in [0., .3]:
            a = np.eye(d)
            a[:2, :2] = [[np.cos(h), -np.sin(h)], [np.sin(h), np.cos(h)]]
            probe = np.linalg.multi_dot(g[::-1]) @ a
            proj = np.eye(d)
            proj[0, 0] = 0
            for b in [6, 10]:
                z = np.eye(d)[0]
                for mat in g+[proj @ probe.T]:
                    z = slot(mat, z, b)
                assert abs(np.linalg.norm(z)-np.sin(h)) <= (1+d*2**-b)**6-1
    return 64


def leverage(rng):
    checks = 0
    for degree in range(1, 5):
        for rank in (1, 2, 3):
            b = rng.normal(size=(60, rank))
            # Include spikes and singular covariances.
            b[-1] *= 3
            if rank == 3:
                b[:, -1] = b[:, 0] - b[:, 1]
            t = b
            for _ in range(1, degree):
                t = np.einsum("ij,ik->ijk", t, b).reshape(len(b), -1)
            c = t.T @ t / len(t)
            ridge = .001
            w = 1+(t*np.linalg.solve(c+ridge*np.eye(len(c)), t.T).T).sum(axis=1)
            assert w.mean() <= 1+comb(rank+degree-1, degree)+1e-7
            for _ in range(20):
                a = rng.normal(size=(2, rank))
                v = np.linalg.norm(b @ a.T, axis=1)
                y = (v**(2*degree)).mean()
                u = ridge*(a*a).sum()**degree
                assert np.all(v**(2*degree) <= w*(y+u)+1e-6)
                x = abs(v+rng.normal(size=len(b))*.01)
                e = np.mean(w*(v-x)**2)
                if y >= u:
                    assert y**(.5/degree) <= np.mean(x**(2*degree))**(.5/degree)+2*np.sqrt(e)
                checks += 1
    return checks


def directions(rng):
    checked = 0
    for d in (4, 8, 20):
        g = rng.normal(size=(120000, d))
        u = g/np.linalg.norm(g, axis=1)[:, None]
        for k in (1, 2, 3):
            z = (d/k)*np.sum(u[:, :k]**2, axis=1)
            theo = (1+2/k)*d/(d+2)
            assert abs(np.mean(z*z)-theo) <= .06
            if d == 4 and k == 1:
                assert np.mean(np.maximum(0., 1-z)) > .39
            # Permute arbitrary eigenvalues, checking the two convex orders.
            weights = rng.dirichlet(np.ones(k))*d
            vals = np.array([(u[:, :k]**2) @ np.roll(weights, j) for j in range(k)])
            assert np.all(np.mean(vals**2, axis=0)+1e-11 >= z*z)
            assert np.all(np.mean(np.minimum(1., vals), axis=0) <= np.minimum(1., z)+1e-12)
            checked += 1
    return checked


if __name__ == "__main__":
    r = np.random.default_rng(179347)
    print("empirical", empirical())
    print("gate programs", gates(r))
    print("leverage comparisons", leverage(r))
    print("angular cases", directions(r))
