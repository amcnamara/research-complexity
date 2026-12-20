"""Small population replay of the backward probes, plus an on-path readout."""
import numpy as np
from itertools import product

R, RIDGE = 100., 1.e-9


def clip(x):
    return np.clip(x, 1/R, R)


def primitive(h):
    c = clip(h)
    return h*np.log(c)-c


def fit(f, pu, q):
    """Small diagnostic convex solve with Newton steps and backtracking."""
    if f.shape[1] == 0:
        return np.zeros((0, len(q.T)))
    start = np.zeros((f.shape[1], len(q.T)))
    eye = np.eye(f.shape[1])
    for j, ref in enumerate(q.T):
        def objective(b):
            z = f@b
            return pu@(primitive(z)-z*np.log(ref)) + RIDGE*(b@b)/2
        b = np.zeros(f.shape[1])
        for _ in range(100):
            z = f@b
            grad = f.T@(pu*np.log(clip(z)/ref)) + RIDGE*b
            if np.linalg.norm(grad) < 1.e-9:
                break
            active = ((z >= 1/R) & (z <= R))
            hess = f.T@((pu*active/clip(z))[:, None]*f) + RIDGE*eye
            step = np.linalg.solve(hess, grad)
            t = 1.
            while objective(b-t*step) > objective(b) - .01*t*(step@grad) + 1.e-15:
                t /= 2
                assert t > 1.e-25
            b -= t*step
        assert np.linalg.norm(grad) < 1.e-6
        start[:, j] = b
    return start


def check(P):
    N = len(P.shape)
    nxt = np.ones((2**N, 1))
    ng = np.zeros((1, 0))
    nb = None
    cost = 0.
    rounds = []
    for t in range(N-1, 0, -1):
        joint = P.reshape(2**t, -1)
        pu, pw = joint.sum(1), joint.sum(0)
        assert min(pu) > 0 and min(pw) > 0
        rows = joint / pu[:, None]
        truth = rows / pw
        rank = np.linalg.matrix_rank(rows)
        child = rows.reshape(len(rows), 2, -1)
        pa = child.sum(2)
        y = (pa[:, :, None]*nxt.reshape(len(rows), 2, -1)).reshape(rows.shape)
        if nb is not None:
            via = np.clip(child@ng@nb, pa[:, :, None]/R, pa[:, :, None]*R)
            assert np.max(abs(y-via.reshape(rows.shape))) < 1e-10
        ref = clip(y/(pu@y+1.e-7))
        def divergence(q):
            return np.sum((pu[:, None]*pw)*(truth*np.log(np.maximum(truth, 1.e-250)/q)-truth+q))
        assert divergence(ref) <= cost + 2.e-7 + (rank+1)/R
        g = np.zeros((len(pw), 0))
        for _ in range(12):
            f = rows@g
            b = fit(f, pu, ref)
            raw = f@b
            pred = clip(raw)
            residual = np.log(pred/ref)
            moment = f.T@(pu[:, None]*residual)
            assert np.linalg.norm(moment+RIDGE*b) < 1.e-5
            assert max((pu[:, None]*pred*residual).sum(0)) < 1.e-5
            trace = np.sum(joint*residual)
            assert divergence(pred) <= divergence(ref)-trace+1.e-5
            if trace >= -1.e-5:
                break
            F = np.sqrt(pu)[:, None]*f
            W = rows@residual.T
            A = np.sqrt(pu)[:, None]*W*np.sqrt(pu)
            assert abs(np.trace(A)-trace) < 1.e-10
            assert np.linalg.matrix_rank(A, tol=1.e-9) <= rank
            assert np.linalg.norm(A@F) <= np.linalg.norm(moment)+1.e-10
            # In the small replay select the best determinant update directly.
            all_cols = np.sqrt(pu)[:, None]*W/(2*np.log(R))
            M = np.eye(len(pu)) + F@F.T
            gains = np.sum(all_cols*np.linalg.solve(M, all_cols), axis=0)
            anchor = int(gains.argmax())
            v = all_cols[:, anchor]
            delta = np.linalg.slogdet(M+np.outer(v, v))[1] - np.linalg.slogdet(M)[1]
            assert abs(delta-np.log1p(gains[anchor])) < 1.e-10
            g = np.column_stack((g, residual[anchor]/(2*np.log(R))))
        else:
            raise AssertionError("probe loop")
        cost = divergence(pred)
        rounds.append((int(rank), g.shape[1]))
        nxt, ng, nb = pred, g, b
    print("rank / probes", rounds, "final divergence", round(cost, 9))
    return ng, nb, nxt


def readout(P, g, b, pred):
    # Sample whole original words; at this cut (after the first symbol)
    # only the prefix on that very word may receive new suffix samples.
    rng = np.random.default_rng(2026)
    p = P.reshape(2, -1)
    rows = p/p.sum(1)[:, None]
    anchors = {}
    while len(anchors) < 2:
        original = rng.choice(p.size, p=p.ravel())
        u = int(original//len(p.T))
        repeat = rng.choice(len(p.T), p=rows[u], size=100000)
        anchors[u] = clip(g[repeat].mean(0)@b)
    test = rng.choice(p.size, p=p.ravel(), size=100000) % len(p.T)
    observed = np.sqrt(anchors[0][test]*anchors[1][test]).mean()
    population = p.sum(0)@np.sqrt(pred[0]*pred[1])
    target = np.sqrt(rows[0]*rows[1]).sum()
    assert abs(observed-target) < .03
    print("sampled / population / target", observed, population, target)


if __name__ == "__main__":
    bits = np.array(list(product([0, 1], repeat=6)))
    for strength in [.85, 1.]:
        law = (1+strength*(-1.)**bits.sum(1)).reshape((2,)*6)/64
        R = 5000. if strength == 1. else 100.
        data = check(law)
        readout(law, *data)
    R = 500.
    bias = np.random.default_rng(7).uniform(.19, .81, (3, 1, 6))
    mix = np.prod(np.where(bits, bias, 1-bias), axis=2).mean(0).reshape((2,)*6)
    readout(mix, *check(mix))
