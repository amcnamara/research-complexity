"""Finite stress tests for the triangle-free score comparison."""
import itertools
import numpy as np

rng = np.random.default_rng(32109)


def peel(J):
    n = len(J) // 2
    mass = (J.reshape(n, 2, n, 2)**2).sum(axis=(1, 3))
    assert np.allclose(mass, mass.T) and not np.any(mass.diagonal())
    mask = (mass > 0).astype(int)
    assert not np.any((mask @ mask) * mask)
    rest = list(range(n))
    order, scales, pivots, forced = [], [], [], []
    counter = np.zeros(n)
    while rest:
        squares = mass[np.ix_(rest, rest)].sum(axis=1)
        k = int(np.argmax(squares))
        if squares[k] <= 1:
            order.extend(rest)
            scales.extend([1.] * len(rest))
            break
        s = 1 / np.sqrt(squares[k])
        pivots.append(len(order))
        i = rest.pop(k)
        order.append(i)
        scales.append(s)
        counter[rest] += mass[i, rest] * s**2
        for j in rest.copy():
            if counter[j] >= 4:
                forced.append(len(order))
                order.append(j)
                scales.append(s)
                rest.remove(j)
    assert len(pivots) >= 4 * len(forced)
    ind = np.array(order)
    d = np.array(scales)
    assert np.all(np.diff(d) >= -1e-14)
    H = np.triu(mass[np.ix_(ind, ind)], 1) * (d[:, None] ** 2)
    assert H.sum(axis=1).max() <= 1 + 1e-12
    assert np.allclose(H[pivots].sum(axis=1), 1.)
    assert H[pivots].sum(axis=0).max() <= 5 + 1e-12
    for _ in range(8):
        bad = rng.random(n) < .07
        surv = [i for i in pivots if not bad[i]]
        assert H[surv][:, ~bad].sum() >= len(pivots) - 6*bad.sum() - 1e-9
    idx = (ind[:, None] * 2 + [0, 1]).ravel()
    return J[np.ix_(idx, idx)], d, len(forced)


def check(J, d):
    n = len(d)
    A = np.triu(J)
    B = np.repeat(d, 2)[:, None] * A
    X = np.array(list(itertools.product([-1., 1.], repeat=2*n)))
    # Compute (5) by exhaustive enumeration with ties.
    field = X @ J
    u = (X + np.sign(field)) / 2
    score = ((u @ A) * u).sum() / len(X)
    assert np.isclose(score, np.abs(field).sum() / (4*len(X)))
    assert score >= np.linalg.norm(J, axis=1).sum() / (4*np.sqrt(3)) - 1e-9
    # Arbitrary perturbed product and a quantized first singular coordinate.
    probs = np.array([.13, .28, .41, .18])
    code = ((X[:, ::2]+1) + (X[:, 1::2]+1)/2).astype(int)
    p = probs[code].prod(axis=1)
    w = p * np.exp(rng.normal(size=len(p)))
    w /= w.sum()
    _, _, vt = np.linalg.svd(B)
    key = np.rint(X @ vt[0]).astype(int) + 8
    rec = np.bincount(key, weights=w)
    budget = w @ np.log(w/p) - rec[rec>0] @ np.log(rec[rec>0])
    means = []
    for k in range(n+1):
        _, inv = np.unique(key, return_inverse=True)
        tot = np.bincount(inv, weights=w)
        sums = np.zeros((len(tot), 2*n))
        np.add.at(sums, inv, w[:, None]*X)
        means.append((sums/tot[:, None])[inv])
        if k < n:
            key = key * 4 + code[:, k]
    integral = jumps = future = 0.
    for k in range(n):
        residual = X - means[k]
        integral += (d[k] - (d[k-1] if k else 0)) * (
            w @ ((residual @ A) * residual).sum(axis=1))
        v = means[k+1] - means[k]
        C = np.repeat(np.minimum(1., d[k]/d), 2)
        jumps += w @ (((v*C) @ B) * v).sum(axis=1)
        future += w @ (v[:, 2*k+2:]**2).sum(axis=1)
    assert np.isclose(jumps, integral, atol=1e-9)
    assert future <= 4*budget + 1e-10


def run():
    for _ in range(24):
        J = np.zeros((10, 10))
        for i in range(5):
            j = (i+1) % 5
            J[2*i:2*i+2, 2*j:2*j+2] = rng.integers(-4, 5, (2, 2))*2.**rng.integers(-4, 9)
        J, d, _ = peel(J+J.T)
        check(J, d)
    # Complete bipartite graphs and blow-ups of a five-cycle.
    for n in [8, 20, 40]:
        for parts in [2, 5]:
            group = np.arange(parts*2*n)//(2*n)
            edges = (group[:, None]-group[None, :]) % parts == 1
            J = edges * rng.choice([-1., 1.], size=edges.shape)
            peel(J+J.T)
            peel(edges.astype(float)+edges.T)
    # A center collects ordinary counter mass at successively lower scales.
    J = np.zeros((66, 66))
    for i in range(16):
        J[2*i, -2] = 10.**(130-8*i)
        J[2*i, 32+2*i] = .2*J[2*i, -2]
    _, d, count = peel(J+J.T)
    assert count and d.min() < 1e-129
    print("24 exhaustive score and conditional covariance comparisons,",
          "12 dense graphs, multiscale forced blocks", count)


if __name__ == "__main__":
    run()
