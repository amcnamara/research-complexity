"""Three-block contraction and the one-cut color control, at small scales."""
from itertools import permutations
import numpy as np


def contraction(rng):
    v = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    group = [i for i in permutations(range(4))
             if sum(i[a] > i[b] for a in range(4) for b in range(a+1, 4)) % 2 == 0]
    g = np.array([v[list(i)].T @ v / 4 for i in group])
    a = g @ v[0]
    X = np.einsum("cij,bjk,ak->bac i", g, g, a, optimize=True).reshape(12, 144, 3)
    which = (X @ v.T).argmax(axis=2)
    cond = [4*(which == i)/which.size for i in range(4)]
    assert np.allclose(np.sum(cond, axis=0), 4/which.size)
    for c in cond:
        assert np.allclose(c.sum(axis=0), 1/144)
        assert np.allclose(c.sum(axis=1), 1/12)
    for i in range(64):
        F = rng.normal(size=(12, i % 7+1)) @ rng.normal(size=(i % 7+1, 144))
        trace = np.linalg.svd(F, compute_uv=False).sum()/F.size**.5
        diff = np.sum(F*(cond[0]-cond[1]))
        dot = np.mean(X*F[:, :, None], axis=(0, 1)) @ (v[0]-v[1])
        assert abs(dot-diff) < 1e-12
        assert abs(diff) <= np.linalg.norm(v[0]-v[1])*trace/3 + 1e-12
    return 64


def orthogonal(rng, n, d):
    q, r = np.linalg.qr(rng.normal(size=(n, d, d)))
    q *= np.sign(np.diagonal(r, axis1=-2, axis2=-1))[:, None, :]
    q[:, :, -1] *= np.sign(np.linalg.det(q))[:, None]
    return q


def test_grid(rng, n=3000, bits=34):
    # Draw block products a,g,c with c g a e fixed. In this scaled test
    # angles are larger than rounding error, smaller than the unit scale.
    h = 2.0**-8
    e = np.eye(5)[0]
    rot = np.eye(5)
    rot[:2, :2] = [[np.cos(h), -np.sin(h)], [np.sin(h), np.cos(h)]]
    a, g = (orthogonal(rng, n, 5) for _ in range(2))
    u = np.broadcast_to(np.eye(5), a.shape).copy()
    u[:, 1:, 1:] = orthogonal(rng, n, 4)
    c = u @ (g @ a).transpose(0, 2, 1)
    scale = 2**bits

    def decode(t):
        return np.trunc(np.clip(t*scale, 1-scale, scale-1))/scale

    shift = rng.random(5)
    colors = {}

    def color(t):
        cells = np.floor(t*(10/h)+shift).astype(int)
        return np.array([colors.setdefault(tuple(v), rng.integers(2)) for v in cells])

    gaps = []
    for cut in (1, 2):
        costs = []
        for last, end in [(c, e), (rot @ c, rot @ e)]:
            assert np.max(abs((last @ g @ a)[:, :, 0]-end)) < 1e-12
            l, r = ((decode(a), decode(last) @ decode(g)) if cut == 1
                    else (decode(g) @ decode(a), decode(last)))
            x, y = color(l[:, :, 0]), color(r[:, 0, :])
            assert np.all((x != y) == x*(1-y)+(1-x)*y)
            costs.append(np.mean(x != y))
        assert costs[0] < .02 and .44 < costs[1] < .56
        gaps.append(costs[1]-costs[0])
    return gaps


if __name__ == "__main__":
    rng = np.random.default_rng(72231)
    print("trace checks", contraction(rng))
    print("scaled grid gaps", test_grid(rng))
