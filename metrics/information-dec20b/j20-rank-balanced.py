"""Finite checks of the balanced interval proof. Exact probabilities up to floating roundoff."""
import numpy as np

rng = np.random.default_rng(555)
counts = dict(calls=0, merge=0, zeros=0, clipped=0, truncated=0, recovered=0)


def op(x):
    return np.linalg.norm(x, ord=2) if x.size else 0.


def ratio(a, b):
    return np.divide(a, b, out=np.zeros_like(a), where=b > 0.)


def check(p, n, C, B, tau):
    assert abs(p.sum()-1.) < 1.e-12

    def block(i, j):
        return p.reshape(2**i, 2**(j-i), -1)

    def norm(x, mu):
        return np.sqrt(mu @ (x.reshape(len(mu), -1)**2).sum(1))

    def compress(f, true, error, mu):
        g = np.einsum('b,bij,bkj->ik', mu, f, f)
        val, vec = np.linalg.eigh(g)
        keep = val > tau

        counts['truncated'] += int(sum((~keep) & (val > 1.e-12)))
        phi = np.einsum('di,bdj->bij', vec[:, keep]/np.sqrt(val[keep]), f)
        assert op(np.einsum('b,bij,bkj->ik', mu, phi, phi)-np.eye(sum(keep))) < 2.e-6
        X = np.einsum('b,bij,bkj->ik', mu, true, phi)
        residual = true - X @ phi
        assert norm(residual, mu) <= 3*error + np.sqrt(g.shape[0]*tau)+1.e-8
        return phi

    def solve(i, j, tests):
        counts['calls'] += 1
        tab = block(i, j)
        pi = tab.sum((1, 2))
        mu = tab.sum((0, 2))
        y = tab.sum((0, 1))
        assert op((tests.T*y) @ tests) <= 2+1.e-8
        h = np.einsum('usy,yl->sul', tab, tests)
        h = ratio(h, mu[:, None, None]*np.sqrt(pi)[None, :, None])
        assert np.linalg.norm(h, axis=(1, 2)).max() <= C*C+1.e-7
        if j-i == 1:
            rot = np.linalg.qr(rng.normal(size=(len(pi), len(pi))))[0]
            return rot @ h, rot @ h, 0., rot
        k = (i+j)//2
        fb, hb, eb, _ = solve(k, j, tests)
        ma, mb = block(i, k).sum((0, 2)), block(k, j).sum((0, 2))
        phi = compress(fb, hb, eb, mb)
        raw = np.einsum('bij,yj->byi', phi, tests).reshape(len(mb)*len(y), phi.shape[1])
        keep = np.linalg.norm(raw, axis=1) <= B
        counts['clipped'] += int(sum(~keep))
        alpha = 4*C
        new = np.column_stack([np.ones(len(raw)), raw*keep[:, None]/alpha])
        fa, ha, ea, rot = solve(i, k, new)
        true = rot @ h
        estimate = (alpha*fa[:, None, :, 1:] @ phi[None]).reshape(true.shape)
        Z = ratio(mu, np.outer(ma, mb).ravel())
        counts['zeros'] += int(sum(Z == 0))
        assert Z.max() <= C+1.e-10 and Z[Z > 0].min() >= 1/C-1.e-10
        zhat = np.clip(estimate[:, :, 0] @ (rot @ np.sqrt(pi)), 1/C, C)
        estimated = estimate/zhat[:, None, None]
        discrepancy = norm(estimate-Z[:, None, None]*true, np.outer(ma, mb).ravel())
        rhs = np.sqrt(2)*alpha*ea + np.sqrt(C)*(3*eb+np.sqrt(hb.shape[1]*tau))
        if not keep.all():
            rhs += np.sqrt(2*C)*4*C*C*raw.shape[1]/B
        assert discrepancy <= rhs+1.e-7
        cost = norm(true-estimated, mu)
        assert cost <= np.sqrt(C)*C*(1+C*C)*discrepancy+1.e-7
        counts['merge'] += 1
        return estimated, true, cost, rot

    for i in range(1, n):
        f, h, err, _ = solve(i, n, np.ones((1, 1)))
        mu = block(i, n).sum((0, 2))
        phi = compress(f, h, err, mu)[:, :, 0]
        row = p.reshape(-1, 2, len(mu)).sum(0)
        estimated = row @ phi @ phi.T
        if B > 100 and tau < 1.e-9:
            assert abs(estimated*mu - row).sum() < 4.e-4
            counts['recovered'] += 1


for coeffs in ((1, .5, .25, 0), (.5, .0625, .25, .125), (1, 1, 1, 1)):
    law = np.ones(1)
    for c in coeffs:
        law = np.kron(law, np.array([1+c, 1-c, 1-c, 1+c])/4)
    for cap, threshold in ((1.e6, 1.e-11), (1.25, .02)):
        check(law, 8, 2., cap, threshold)

for _ in range(3):
    p = rng.uniform(.8, 1.2, size=128)
    for cap, threshold in ((1.e6, 1.e-11), (1.25, .01)):
        check(p/p.sum(), 7, 3., cap, threshold)
print(counts)
assert all(counts.values())
