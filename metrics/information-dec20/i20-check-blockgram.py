"""Exact tests on a skew ternary by binary by binary law."""
from fractions import Fraction as F
from itertools import combinations, product
import numpy as np

cells = list(product(range(3), (1, -1), (1, -1)))
q = len(cells)
f = np.array([(1, -1, 0)[a] for a, b, c in cells], dtype=object)
g = np.array([(1, 1, -2)[a] for a, b, c in cells], dtype=object)
b = np.array([b for a, b, c in cells], dtype=object)
c = np.array([c for a, b, c in cells], dtype=object)
w = np.stack([f, g, b, c, f*b, f*c, g*b, g*c, b*c], axis=1)
v = np.stack([f*b*c, g*b*c], axis=1)
energy = (3*f-2*g)*b*c + f*b + 2*g + c-3*b
raw = np.array([F(2)**e for e in energy], dtype=object)
p = raw*raw/(raw@raw)
s = np.stack([f+3*b*c, g-2*b*c], axis=1)


def missing():
    assert min(p) > 0 and sum(p) == 1
    assert not (v.T @ w).any() and not v.sum(axis=0).any()
    # In base two log units, twice the energy differs from ||S||² by
    # a proper sum. All tests include both independent full directions.
    logp = 2*energy
    norm = (s*s).sum(axis=1)
    contrasts = v.T @ logp
    assert all(contrasts) and not (v.T @ (logp-norm)).any()
    # Test a four-cycle with orthogonal nonedges.
    frame = np.array([[1, 0], [F(3, 5), F(4, 5)], [0, 1],
                      [-F(4, 5), F(3, 5)]], dtype=object)
    gram = frame @ frame.T
    assert gram[0, 2] == gram[1, 3] == 0
    cross = np.kron(gram-np.eye(4, dtype=int), s@s.T)
    assert not (np.kron(np.eye(4, dtype=int), v.T) @ cross).any()
    assert not cross[:q, 2*q:3*q].any()
    for vec, target in zip(v.T, contrasts):
        for step in (min(p)/4, -min(p)/4):
            z = p + step*vec
            assert min(z) > 0 and sum(z) == 1 and not ((z-p) @ w).any()
            def cov(x):
                return (s.T*x) @ s-np.outer(x@s, x@s)
            assert np.trace(cov(z)-cov(p)) == step*target
    print("min mass", min(p), "both log contrasts", list(contrasts))


def walk():
    # Columns are probability-space edge transfers with exact square roots.
    # Use a second, reversed law. Reject transfers touching tiny masses.
    zeta = F(1, 10**7)
    edges = []
    u = np.concatenate([p, p[::-1]])
    for j, r in enumerate((raw, raw[::-1])):
        for a, d in combinations(range(q), 2):
            if min(u[j*q+a], u[j*q+d]) >= zeta:
                e = np.zeros(2*q, dtype=object)
                e[j*q+a] = r[a]*r[d]/(r@r)
                e[j*q+d] = -e[j*q+a]
                edges.append(e)
    a = np.stack(edges, axis=1)
    w2 = np.kron(np.eye(2, dtype=int), s)
    h = w2 @ np.array([1, 2, -3, 1], dtype=object)
    row = a.T @ h
    assert row@row
    active = a-np.outer(a@row, row)/(row@row)
    assert not (h@active).any()
    assert all(not part.sum(axis=0).any() for part in np.split(active, 2))
    assert not active[u < zeta].any()
    # Deficit is the sum of variances of the two functions in each block.
    def deficit(x):
        return x@(w2*w2).sum(axis=1)-(x@w2)@(x@w2)
    def gain(m):
        return ((m.T@w2)**2).sum()
    assert 0 <= gain(active) <= gain(a) <= deficit(u)
    assert gain(a)-gain(active) == ((w2.T@(a@row))**2).sum()/(row@row)
    step = zeta/8
    loss = F(0)
    for e in active.T:
        assert min(u-step*abs(e)) >= 0
        loss += deficit(u)-(deficit(u-step*e)+deficit(u+step*e))/2
    assert loss == step**2*gain(active)
    print("eligible transfers", len(edges), "retained gain fraction",
          float(gain(active)/deficit(u)))


if __name__ == "__main__":
    missing()
    walk()
