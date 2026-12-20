"""Finite controls for the proof of (1). Run with python3.13 -B and NumPy."""
from itertools import combinations, product
import numpy as np

rng = np.random.default_rng(4141)


def cn(shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def maxvol(a, good):
    # One row per input, one column per context including terminal component.
    idx = np.flatnonzero(good)
    u, d, _ = np.linalg.svd(a[idx], full_matrices=False)
    basis = u[:, d > d[0]*1e-10]
    cand = np.array(list(combinations(range(len(idx)), basis.shape[1])))
    i = cand[np.argmax(abs(np.linalg.det(basis[cand])))]
    c = np.zeros((len(good), len(i)), dtype=complex)
    c[idx] = basis @ np.linalg.inv(basis[i])
    assert abs(c).max() < 1+1e-10
    assert np.allclose(c[idx] @ a[idx[i]], a[idx])
    return idx[i], c


def pins():
    # Three contiguous segments of two letters each. Auxiliary error label
    # depends on a rare prepended pair. Compare tests with and without pins.
    cores = cn((3, 3, 2, 2, 2))
    mat = np.einsum("taji,tbik->tabjk", cores[:, :, 0], cores[:, :, 1])
    mat[0, 0] *= 100
    mat = mat.reshape((3, 9, 2, 2))
    f = np.einsum("aij,bjk,ckl,i->abcl", *mat, cn((2,)))
    delta = np.zeros((9, 9, 9))
    delta[:3, :3] = 1
    prob = np.repeat(np.array([.01, .49, .5])/3, 3)
    pinned, transforms, kills = [], [], []
    thresholds = [.001, .02, .05, .2, .4, .7]
    for t in range(3):
        conditional = []
        for config in product(*[[None, *i] for i in pinned]):
            weights = [prob if i is None else np.eye(9)[i] for i in config]
            weights += [prob]*(2-t)
            conditional.append(np.einsum("ijk,j,k->i", np.moveaxis(delta, t, 0), *weights))
        worst = np.max(conditional, axis=0)
        good = worst <= thresholds[2*t+1]
        init = np.array([.01, .49, .5]) @ worst.reshape(3, 3) <= thresholds[2*t]
        if t == 1:
            assert max(conditional[0]) < thresholds[3] and (~good).sum() == 3
        a = np.moveaxis(f, t, 0).reshape(9, -1)
        base0, c0 = maxvol(a.reshape(3, 3, -1).transpose(1, 0, 2).reshape(3, -1), init)
        base1, c1 = maxvol(a, good)
        pinned.append(base1)
        c, dead = [], []
        for i in range(3):
            bad = not good[3*i+base0].all()
            c.append(c0 @ c1[3*i+base0] * int(not bad))
            dead.extend([bad]*3)
        transforms.append(np.vstack(c))
        kills.append(np.array(dead))
    table = f[np.ix_(*pinned)]
    checks = 0
    for mask in product(range(2), repeat=3):
        factors = [np.eye(len(pinned[t])) if pin else transforms[t] for t, pin in enumerate(mask)]
        got = np.einsum("abcj,ia,kb,lc->iklj", table, *factors)
        where = [pinned[t] if pin else np.arange(9) for t, pin in enumerate(mask)]
        true = f[np.ix_(*where)].copy()
        for t, pin in enumerate(mask):
            if not pin:
                np.moveaxis(true, t, 0)[kills[t]] = 0
        assert np.allclose(got, true)
        checks += true[..., 0].size
    print("pinned tuples, blocked segment counts:", checks, [int(x.sum()) for x in kills])


def symmetric():
    # Smooth singular covariance. A column w varies through the weights too.
    # Deliberately make the center probe nonzero, unlike an exact kernel test.
    worst = 0.
    for i in range(40):
        b = cn((4, 6))
        z = cn((4, 6))
        p = np.array([2.**(-i), 1., 1., 1.])
        p /= p.sum()
        def moments(t):
            y = b*np.cos(t)+z*np.sin(t)
            s = y.T @ np.diag(p) @ y.conj()
            inv = np.linalg.inv(s+.01*np.eye(6))
            w = 1 + np.einsum("ai,ij,aj->a", y.conj(), inv, y).real
            return y.T @ np.diag(p*w) @ y.conj()
        lam = .2
        a = moments(0)
        inv = np.linalg.inv(a+lam*np.eye(6))
        step = 1e-5
        ap = (moments(step)-moments(-step))/(2*step)
        probe = cn((3, 6))
        d = probe @ ap @ inv
        # Regression coefficient identity without any commutativity.
        lhs = -d @ ap @ probe.conj().T-probe @ ap @ d.conj().T+d @ a @ d.conj().T
        rhs = -probe @ ap @ inv @ ap @ probe.conj().T - lam*d @ d.conj().T
        assert np.allclose(lhs, rhs)
        for h in [.05, .01]:
            plus, minus = moments(h), moments(-h)
            s = np.sin(h)
            u = probe/s
            raw = sum((u-i*d) @ g @ (u-i*d).conj().T for i, g in [(1, plus), (-1, minus)])/2
            even, odd = (plus+minus)/2, (plus-minus)/2
            expanded = (u @ even @ u.conj().T + d @ even @ d.conj().T
                        - u @ odd @ d.conj().T - d @ odd @ u.conj().T)
            worst = max(worst, np.linalg.norm(raw-expanded)/np.linalg.norm(raw))
    assert worst < 1e-12
    print("symmetric expansions, maximum relative error:", 80, worst)


def chain():
    # Exact coefficient tensor of (2) as a terminal-vector map, k=3.
    # Each hidden symbol is an independent retained row and column index.
    k = 3
    q = np.zeros((8, 8, 8, 8))
    for word in product(range(8), repeat=k):
        tr = [(i//4, (i//2) % 2, i % 2) for i in word]
        if tr[0][0] or tr[-1][1] or any(tr[i][1] != tr[i+1][0] for i in range(k-1)):
            continue
        label = sum(a[2] << j for j, a in enumerate(tr))
        q[word+(label,)] = 1
    pin = np.eye(8)
    disp = np.vstack([pin, [(pin[i]+pin[j])/np.sqrt(2) for i, j in combinations(range(8), 2)]])
    all_tests = np.vstack([pin, np.zeros(8), disp, -disp])
    def evaluate(rows):
        amps = np.einsum("abci,xa,yb,zc->xyzi", q, *rows, optimize=True)
        return np.sum(abs(amps)**2, axis=-1)
    # B_y = random unit phase times (1,z). Center has z=0.
    # w = 1 + ||B_y||²/(tau+||B_y||²). A' J B_x responds by w/(w+lambda).
    tau, lam = .2, 1e-6
    w0 = 1+1/(1+tau)
    root = evaluate([all_tests]*3)
    checks = 0
    for j in range(4):
        actual = [disp*w0/(w0+lam)]*j + [all_tests]*(3-j)
        target = [disp]*j + [all_tests]*(3-j)
        scaled = evaluate(actual)
        ref = evaluate(target)
        assert np.allclose(scaled, ref*(w0/(w0+lam))**(2*j))
        if j < 3:
            assert not np.moveaxis(scaled, j, 0)[8].any()
        checks += scaled.size
    # Invalid tuples vanish, compatible paths give unit norm.
    assert np.count_nonzero(root[:8, :8, :8]) == 32
    print("stagewise configurations:", checks)


def budgets():
    # Powers of m in the proof, before asymptotically negligible factors.
    for k in range(2, 501):
        t, c = 100000, 10**7*k
        total = c*((t+1)*k+2)
        assert -total + c*(t+1)*k == -2*c
        assert -c + (36*100000 + 60000)*k < -5000000*k
        assert -5000000*k + (61000+1100)*k < -1000000*k
        assert 3*total - 2*total > 0
    assert 10*(2 + 7*(1-t)) < -2*600000
    assert 6000+282-30000 < -20000
    assert -500000+1000 < -490000
    assert -1000+282 < -30
    assert 200+568-30000 < -30
    print("budget instances:", k-1)


if __name__ == "__main__":
    budgets()
    pins()
    symmetric()
    chain()
