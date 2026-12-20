"""Enhanced conditioning and thinning, exact small TV plus numerical Grams."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def tv(p, q):
    return sum(abs(a-b) for a, b in zip(p, q, strict=True))/2


def pair(p, t):
    d = len(p)//2**t
    out = []
    for i in range(0, len(p), d):
        row = p[i:i+d]
        total = sum(row)
        out.extend(x*y/total if total else F(0) for x, y in product(row, repeat=2))
    return out


def exact():
    # hidden past bit, X, Y. X and Y are correlated with the past.
    checks = 0
    for k in (2, 5, 48, 4096):
        e = F(1, 2**k)
        p = [F(0)]*8
        p[0], p[3], p[7] = 1-e, e/3, 2*e/3
        for j, l in product((0, 1, 2, 3), repeat=2):
            a, b = j*e, l*e
            A, B = [1-a, a], [1-b, b]
            prob = [1-e, e]
            w = [x*min(1, A[s]/prob[s])*min(1, B[t]/prob[t])
                 for x, (_, s, t) in zip(p, product(range(2), repeat=3), strict=True)]
            m = sum(w)
            assert 1-m <= tv(prob, A)+tv(prob, B)
            z = [x/m for x in w]
            assert tv(p, z) <= 1-m
            total = F(0)
            for i in range(4):
                x, y = divmod(i, 2)
                q = A[x]*B[y]
                if not q:
                    assert z[i]+z[i+4] == 0
                else:
                    total += (z[i]+z[i+4])**2/q
            assert total*m*m <= 2
            for t in (1, 2):
                assert tv(pair(p, t), pair(z, t)) <= 3*tv(p, z)
                checks += 1
    print(checks, "exact pair checks to 2^-4096")


def grams():
    rng = np.random.default_rng(920)
    changed = 0
    for r, width in product((1, 2, 3, 4), range(1, 13)):
        # hidden past h, local prefix u, suffix w. Rank r at the current cut.
        p = np.einsum("hui,iw->huw", rng.random((8, 3, r))**3, rng.random((r, 12))**2)
        p /= p.sum()
        q = rng.random((3, 12))+0.02
        q /= q.sum()
        # A change depending on the local word preserves fixed-u rank.
        p *= rng.random((3, 12))
        p /= p.sum()
        local = p.sum(axis=0)
        C = (local**2/q).sum()
        J, tilde = np.zeros((2, width, width))
        B = 1.25
        for u in range(3):
            pu = p[:, u, :]
            assert np.linalg.matrix_rank(pu) <= r
            qu = q[u]/q[u].sum()
            v = np.linalg.qr(rng.normal(size=(12, width)))[0]
            z = v/np.sqrt(qu[:, None])
            j = z*np.minimum(1, B/np.linalg.norm(z, axis=1))[:, None]
            assert np.linalg.eigvalsh(j.T @ (qu[:, None]*j))[-1] <= 1+1e-10
            row = pu @ j
            J += np.outer(row.sum(axis=0), row.sum(axis=0))/pu.sum()
            add = row.T @ (row/pu.sum(axis=1)[:, None])
            assert np.linalg.matrix_rank(add, tol=1e-10) <= r
            tilde += add
        assert np.linalg.eigvalsh(tilde-J)[0] > -1e-10
        assert np.trace(tilde) <= r*B*np.sqrt(C)
        changed += np.linalg.norm(tilde-J) > 1e-10
    print(changed, "strict increases in 48 Grams")
    assert changed == 36


if __name__ == "__main__":
    exact()
    grams()
