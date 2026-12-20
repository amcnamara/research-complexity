"""Fourier moments, split phases, suffix cosine factors, rational row stress."""
from itertools import product
from math import pi, sqrt
import numpy as np


def run(groups, r, period, floor):
    m = groups//2
    n, q = 2, 8
    grid = np.arange(q)
    k = np.arange(n)
    basis = np.exp(2j*pi*np.outer(k, grid/q))/sqrt(q)

    def p(x):
        return abs(basis.conj().T @ np.exp(2j*pi*k*x/period))**2/n

    def conv(a, b):
        return sum(b[i]*np.roll(a, i) for i in range(q))

    h = {x: conv(p(x), p(0)) for x in range(-r, r+1)}
    for x in h:
        moment = h[x] @ np.exp(2j*pi*(grid/q-x/period))
        assert abs(moment-(1-1/n)**2) < 1e-12
        for u in range(-r, r+1):
            if abs(u)+abs(x-u) <= r:
                assert np.max(abs(conv(p(u), p(x-u))-h[x])) < 1e-12

    def kron(rows):
        a = 1
        for row in rows:
            a = np.kron(a, row)
        return a

    z = period/sqrt(r)*((grid/q+0.5) % 1-0.5)
    points = z[np.array(list(product(grid, repeat=groups)))]
    f = floor+(abs(np.sum(points[:, :m]*points[:, m:], axis=1)) <= 1/sqrt(m))
    # Smear the measurement effects locally, before combining them.
    effects = np.stack([sum(p(0)[a]*np.outer(basis[:, (j-a)%q],
                                                   basis[:, (j-a)%q].conj())
                            for a in range(q)) for j in grid])
    gram = sum(weight*kron(effects[j] for j in labels)
               for weight, labels in zip(f, product(grid, repeat=groups)))
    freq = np.array(list(product(k, repeat=groups)))
    size = len(freq)
    order = list(range(groups))*r
    cosine = [np.cos(2*pi*(u[:, None]-u[None, :])/period) for u in freq.T]

    def upper(t):
        val = gram.copy()
        for g in range(groups):
            val *= cosine[g]**order[t:].count(g)
        return np.linalg.cholesky(val).conj().T

    factor = upper(0)
    state = factor @ np.ones(size)
    paths = {tuple(): state/np.linalg.norm(state)}
    for t, g in enumerate(order):
        nxt = upper(t+1)
        op = {a: nxt @ np.diag(np.exp(2j*pi*a*freq[:, g]/period)/sqrt(2))
              @ np.linalg.inv(factor) for a in (-1, 1)}
        assert np.linalg.norm(sum(v.conj().T@v for v in op.values())-np.eye(size)) < 1e-10
        paths = {word+(a,): v@u for word, u in paths.items() for a, v in op.items()}
        factor = nxt
    truth, sim = [], []
    for word, u in paths.items():
        sums = np.array(word).reshape(r, groups).sum(axis=0)
        truth.append(kron(h[x] for x in sums) @ f)
        sim.append(np.vdot(u, u).real)
    tv = sum(abs(np.array(truth)/sum(truth)-sim))/2
    assert tv < 1e-10 and max(truth) > min(truth)
    print("dimension", size, "paths", len(paths), "TV", tv)


def rows(d):
    # Signed coordinate perturbations of a shrunken isometry, integer units.
    scale = 1 << 36
    shrink = scale//128
    step = shrink//(100*d*d)
    assert step
    y = np.full((2*d, d), step, dtype=object)
    for j in range(d):
        y[j, j] += scale-shrink
        y[d+j, j] *= -1
    defect = scale**2*np.eye(d, dtype=object)-y.T@y
    residual = np.diag(defect)*2-abs(defect).sum(axis=1)
    assert min(residual) > 0
    for v in (np.ones(d, dtype=object), np.arange(d, dtype=object)-d//2):
        signed = sum(abs(defect[i, j])*(v[i]-v[j])**2 for j in range(d) for i in range(j))
        assert v@defect@v == signed+sum(residual*v**2)
    print("integer rows", d, "positive residual", min(residual))


if __name__ == "__main__":
    run(2, 5, 3, 2**-32)
    run(4, 2, 3, 1/8)
    for dim in (1, 8, 64, 256):
        rows(dim)
