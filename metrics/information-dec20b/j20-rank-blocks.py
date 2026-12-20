"""Population controls. Floating point tests, without empirical estimation."""
import numpy as np
from itertools import product


def law(depth, strength):
    out = []
    for w in product(range(2), repeat=1+3*depth):
        p = 0.5
        for i in range(depth):
            old, left, right, new = w[3*i:3*i+4]
            p *= (1 + strength*(-1)**(old+left+right+new))/8
        out.append(p)
    assert np.isclose(sum(out), 1)
    return np.array(out)


def auxiliary(p, start, length, g):
    # Each block has marginal reference uniform. Right PCA per terminal test.
    n, k = 2**start, 2**length
    z = p.reshape(n, k, len(g))
    pi = z.sum(axis=(1, 2))
    truth = (z @ g) / pi[:, None]
    v = np.ones((1, 1))
    different = 0
    for t in reversed(range(length)):
        expansion = np.kron(np.eye(2)*np.sqrt(2), v)
        width = len(expansion)
        y = p.reshape(n*2**t, width, len(g))
        pr = y.sum(axis=(1, 2))
        cond = y.reshape(len(y), -1)/pr[:, None]
        # Inner cut pair on the entire remaining suffix including post-block letters.
        probes = np.kron(expansion, g[:, None])
        means = cond @ probes
        gram = means.T @ (pr[:, None]*means)
        if t == 0:
            # No extra pair at the initial cut to get these means. The start
            # pair estimates their Gram or cross terms with other probes.
            assert np.allclose(truth, means @ (expansion.T/k))
            return means, expansion.T/k, different
        earlier = means.reshape(n, 2**t, -1)
        a = pr.reshape(n, -1)/pi[:, None]
        coarser = (earlier*a[:, :, None]).sum(axis=1)
        diff = gram - coarser.T @ (pi[:, None]*coarser)
        assert np.linalg.eigvalsh(diff).min() > -1e-10
        different += np.linalg.norm(diff) > 1e-7
        eig, vec = np.linalg.eigh(gram)
        assert (eig > 1e-9).sum() <= 2
        v = expansion @ vec[:, -2:]
        assert np.allclose(v.T @ v, width*np.eye(v.shape[1]))
    raise AssertionError("unreachable")


def check(depth, strength):
    p = law(depth, strength)
    probes = np.ones((1, 1))
    coef = np.ones((1, 1))
    count, different = 0, 0
    for start, length in [(1+3*i, 3) for i in reversed(range(depth))]+[(0, 1)]:
        n = 2**start
        aux = [auxiliary(p, start, length, g) for g in probes.T]
        different += sum(tup[2] for tup in aux)
        u = np.column_stack([tup[0] for tup in aux])
        d = len(aux[0][1])
        t = np.kron(np.eye(len(aux)), aux[0][1])  # replaced per block below
        for i, (_, e, _) in enumerate(aux):
            t[i*d:(i+1)*d, i*2**length:(i+1)*2**length] = e
        # One coefficient array for each x and following w.
        c = np.einsum("ijx,jw->ixw", t.reshape(len(u.T), len(aux), -1), coef)
        c = c.reshape(len(u.T), -1)
        pr = p.reshape(n, -1).sum(axis=1)
        cond = p.reshape(n, -1)/pr[:, None]
        assert np.allclose(u @ c, cond)
        # Only Grams below are needed by the learner. Validate against true columns.
        bu = u.T @ (pr[:, None]*u)
        tests = np.zeros((cond.shape[1], 0)) if start else np.ones((cond.shape[1], 1))
        while True:
            f = cond @ tests
            cu = u.T @ (pr[:, None]*f)
            if not start:
                break
            val, vec = np.linalg.eigh(cu @ cu.T - 2*bu + 1e-6*np.eye(len(bu)))
            if val[0] >= 0:
                break
            score = vec[:, 0] @ bu @ c
            tests = np.column_stack((tests, np.where(score >= 0, 1, -1)))
            assert tests.shape[1] < 100
        ff = f.T @ (pr[:, None]*f)
        if start:
            assert np.linalg.eigvalsh(ff)[-2] >= 1-1e-6
        coef = np.linalg.pinv(ff, rcond=1e-10) @ cu.T @ c
        probes = tests
        assert np.allclose(f @ coef, cond)
        count += tests.shape[1]
    assert np.abs(coef[0]-p).sum() < 1e-10
    return count, different


if __name__ == "__main__":
    runs = [check(d, k) for d in (1, 2, 3) for k in (0.5, 0.625, 0.75)]
    print(len(runs), "chains;", sum(z[0] for z in runs), "tests incl constants;")
    print(sum(z[1] for z in runs), "inner Grams changed by an earlier split")
    assert sum(z[1] for z in runs) > 0
