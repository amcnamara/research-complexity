"""Small finite replays for the priced posterior proof. No sampling oracle needed."""
from fractions import Fraction as F
from itertools import product

import numpy as np


def simplex(y):
    """Project rows to probability vectors."""
    z = -np.sort(-y, axis=1)
    b = (np.cumsum(z, axis=1)-1) / np.arange(1, y.shape[1]+1)
    ans = np.maximum(0., y-np.max(b, axis=1, keepdims=True))
    assert np.max(abs(ans.sum(1)-1)) < 1e-10
    return ans


def prices():
    # The clean row takes three values. The empirical proportions pay
    # more than the population mass on two of them, and less on the last.
    categories = [0, 0, 1, 1, 1, 2]
    prob = (F(29, 100), F(47, 100), F(24, 100))
    t = F(24, 100)-F(1, 6)
    count = 0
    for w in product([0, 1, 3, 4], repeat=len(categories)):
        # Use a cheapest copy. Check empirical sublevel coverage at all prices.
        s = [min(x for x, j in zip(w, categories) if j == i) for i in range(3)]
        for level in range(5):
            miss = sum(p for u, p in zip(s, prob) if u > level)
            assert miss <= F(sum(x > level for x in w), len(w))+t
        assert sum(p*x for p, x in zip(prob, s)) <= F(sum(w), len(w))+4*t
        count += 1
    return count


def game(use_prices):
    # One mislabeled anchor amongst m approximates an entire typical class.
    # The other anchors include representatives of that class as well.
    m = 24
    original = np.eye(3)
    hidden = original[np.repeat(np.arange(3), m//3)]
    actual = hidden.copy()
    actual[0] = original[1]
    d = np.abs(hidden-actual).sum(1)
    a = np.zeros((3, 2*m+1))
    # Start with a blind tie preferring the bad anchor for one row.
    a[:, -1] = 1.
    a[1, [0, -1]] = .5
    lam = np.zeros(m)
    smooth = .1
    step = .00016
    totals = []
    for i in range(12000):
        # Tests depend on the current interpolation. All row directions
        # are included so the maximum is exactly the current L1 discrepancy.
        C = 2*(a[:, :m]-a[:, m:2*m])
        rho = a[:, :m]+a[:, m:2*m]
        residual = original-C@actual
        H = np.sign(residual)
        g = np.vstack((H, -H))
        B = -2*g@actual.T
        mat = np.column_stack((B, -B, np.zeros(len(g))))
        s = original@g.T
        def update(act):
            z = simplex((s+act@mat.T)/smooth)
            grad = z@mat+2*np.r_[lam, lam, 0.]
            return simplex(act-step*grad)
        M = np.max(s+a@mat.T, axis=1)
        assert np.max(abs(M-np.abs(residual).sum(1))) < 1e-10
        assert step*np.linalg.norm(mat, 2)**2 <= 2*smooth+1e-12
        other = np.roll(a, 1, axis=0)
        next_a = update(a)
        assert np.linalg.norm(next_a-update(other)) <= np.linalg.norm(a-other)+1e-10
        totals.append((M.mean(), 2*(rho@d).mean(), 2*rho[:, 0].mean()))
        if use_prices:
            lam = np.clip(lam+2*step*(rho.mean(0)-1/m), 0., 2.)
        a = next_a
    return np.array(totals[-500:]).mean(0)


def gated(n, flip):
    # Explicit conditional rows and blocks. A predictor independent of the
    # hidden table takes the product fit. Check (11) for every block suffix.
    word = np.arange(2**(n+3))
    x, gate, w, y = word >> (n+2), (word >> (n+1)) & 1, (word >> 1) % (2**n), word & 1
    bit = (w ^ (w >> 2) ^ (flip*x)) & 1
    rho = n**-2
    base = np.where(gate, rho, 1-rho)/(2**(n+2))
    p = base*np.where(gate, np.where(bit == y, 1.8, .2), 1.)
    assert abs(np.abs(p-base).sum()/2-.4*rho) < 1e-12
    target = np.sum(p*np.log(p/base))
    active = p[gate == 1].reshape(2, -1)
    active /= active.sum(1)[:, None]
    assert abs(np.sqrt(active.prod(0)).sum()-(.6 if flip else 1.)) < 1e-12
    count = 0
    for width in (1, 2, 4):
        for offset in range(1, width+1):
            cuts = [0, *range(offset, n+3, width), n+3]
            total = 0.
            for l, r in zip(cuts, cuts[1:]):
                t = p.reshape(2**l, 2**(r-l), -1)
                s = t.sum(0)/t.sum((0, 1))
                fit = base.reshape(t.shape)
                reverse = fit.sum(0)/fit.sum((0, 1))
                # Child prefix posterior exactly true. Perturb the normalizer
                # and check the conditional loss difference (11) pointwise.
                pi = t.sum((1, 2))[:, None, None]
                z = t.sum(2)[:, :, None]/pi
                pnext = t/(t.sum(2)[:, :, None]*t.sum((0, 1)))
                yhat = z*pnext
                B = (pi*yhat).sum(0)
                c = B+1e-6
                pred = yhat/c
                cur = t/(pi*t.sum(0))
                direct = s*np.sum(pi*(cur*np.log(cur/pred)-cur+pred), axis=0)
                paid = s*np.log(s/c)-s+c
                assert np.max(abs(direct+paid-(c-B)*(1-s/c))) < 1e-11
                total += np.sum(t.sum(0)*np.log(s/reverse))
                count += s.size
            assert abs(total-target) < 1e-11
    return count


if __name__ == "__main__":
    print("price configurations", prices())
    for priced in [False, True]:
        print("priced", priced, "mean residual, contamination charge, bad usage", game(priced))
    print("gated letter/suffix checks", sum(gated(n, flip) for n in (4, 8, 10) for flip in (0, 1)))
