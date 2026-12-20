"""Finite diagnostics for j20-rank-score. Uses small illustrative thresholds."""
import numpy as np

rng = np.random.default_rng(319)
counts = dict(grads=0, trace=0, stops=0, clips=0, sweeps=0)


def marginal(p, i):
    return p.reshape(2**i, -1).sum(1)


def normalized(x):
    return x / x.sum()


def validate(p, s, n):
    delta = 0.
    for i in range(n):
        prior = marginal(p, i)
        a = marginal(p, i+1).reshape(-1, 2) / prior[:, None]
        b = marginal(s, i+1).reshape(-1, 2) / marginal(s, i)[:, None]
        observed = np.eye(2) - b[:, :, None] - b[:, None, :] + (b*b).sum(1)[:, None, None]
        term = np.einsum('i,ij,ik,ijk', prior, a, a, observed)
        assert abs(term - prior @ ((a-b)**2).sum(1)) < 1.e-12
        delta += term
    tv = abs(p-s).sum()/2
    assert delta/(4*n) <= tv+1.e-12 and 2*tv <= np.sqrt(n*2*delta)+1.e-12


def sweep(p0, s0, m, r, B, K):
    p, s = marginal(p0, m), marginal(s0, m)
    v = np.ones((1, 1))
    mask = np.ones_like(s)
    later = np.sqrt(p)
    x, w = {}, {}
    tau = np.full(p.size, m)
    ratio = np.sqrt(p/s)
    H = 1.4
    for t in reversed(range(m)):
        v = np.kron(np.eye(2), v)
        pp, ss = marginal(p, t), marginal(s, t)
        tau[np.repeat(pp > H*ss, v.shape[0])] = t
        z = np.sqrt(ss[:, None]/s.reshape(pp.size, -1))[:, :, None]*v
        size = np.linalg.norm(z, axis=-1).ravel()
        c = B/np.maximum(size, B)
        counts["clips"] += int(sum(c < 1))
        z = z.reshape(p.size, -1)
        C = z.T @ ((c*c*p)[:, None]*z)
        vals, axes = np.linalg.eigh(C)
        if vals[-1] > 1.04:
            a = axes[:, -1]
            T = np.outer(ss, (v @ a)**2).ravel()
            theta = .08/(8*B**2)
            new = theta*T + (1-theta)*s
            ss0 = s0 * np.repeat(new/s, p0.size//s.size)
            assert abs(ss0.sum()-1) < 1.e-11
            gain = p0 @ np.log(ss0/s0)
            assert gain >= theta*.08/4 and abs(gain-p @ np.log(new/s)) < 1.e-12
            counts['grads'] += 1
        mask *= c
        F = ((mask*p)[:, None]*z).reshape(pp.size, -1, z.shape[1]).sum(1)/pp[:, None]
        J = F.T @ (pp[:, None]*F)
        assert np.trace(J) <= r*vals[-1]+1.e-10
        counts['trace'] += 1
        x[t] = mask*later/np.sqrt(s)
        assert np.all(abs(x[t]) <= B*np.repeat(np.sqrt(pp/ss), v.shape[0])+1.e-10)
        if t and K < v.shape[1]:
            valsj, directions = np.linalg.eigh(J)
            assert valsj[-K-1] <= r*vals[-1]/(K+1)+1.e-11
            v = v @ directions[:, -K:]
        assert np.linalg.norm(v.T @ v - np.eye(v.shape[1])) < 1.e-11
        later = (np.sqrt(p).reshape(pp.size, -1) @ v @ v.T).ravel()
        w[t] = mask*later/np.sqrt(s)
    terminal = np.choose(tau-1, [x[i] for i in range(m)])
    counts['stops'] += int(sum(tau < m))
    assert abs(terminal).max() <= B*np.sqrt(H)+1.e-11
    good = (tau == m) & (mask == 1)
    assert np.allclose(terminal[good], ratio[good])
    rhs = w[0].copy()
    for i in range(m):
        rhs += (i < tau)*(x[i]-w[i])
        if i:
            rhs += (i < tau)*(w[i]-x[i-1])
    assert abs(terminal-rhs).max() < 1.e-10
    tv = .5*abs(p-s).sum()
    assert p @ (ratio*good) >= 1+tv**2/2-3*p[~good].sum()-1.e-10
    counts["sweeps"] += 1


for n in range(3, 10):
    for r in range(1, 5):
        p = np.zeros(2**n)
        for _ in range(r):
            row = np.ones(1)
            for i in range(n):
                row = np.kron(row, normalized(.05+rng.random(2)**4))
            p += row/r
        for s in (np.full_like(p, 2.**-n), normalized(p+.00005), normalized(rng.random(p.size)**4)):
            validate(p, s, n)
            for m in range(1, n+1):
                sweep(p, s, m, r, 3., r+1)

normal = np.array([1., -1., 1.])
L = np.eye(3)-np.outer(normal, normal)/3
for k in range(4, 24):
    d = 2.**(-k)
    root = np.array([np.sqrt(1-d*d), 0., d])
    s = np.array([(1-d**6)/2]*2+[d**6])
    score = (root**2) @ ((L @ root)/np.sqrt(s))
    assert score < -.2/d
assert all(counts.values())
print(counts, "signed terminal tests", 20)
