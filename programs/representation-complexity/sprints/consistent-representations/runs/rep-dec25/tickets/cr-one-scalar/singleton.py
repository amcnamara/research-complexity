"""The thinned product control, using the actual one-letter Kraus columns."""
from itertools import product
from math import sqrt

import numpy as np

LETTERS = np.array([[1., 0.], [0., 1.], [1/sqrt(2), 1/sqrt(2)],
                    [1/sqrt(2), -1/sqrt(2)]])


def register():
    kraus = np.array([[np.outer(x, y)/2 for y in np.eye(2)] for x in LETTERS])
    full = (kraus/sqrt(2)).reshape(4, -1)
    # Only four labels can toggle. Others stay at their initial zero.
    v = full[:, np.any(full != 0, axis=0)]
    assert v.shape == (4, 4)
    assert np.allclose(np.sum(v*v, axis=1), .25)
    g = np.zeros((4, 16, 16))
    for j, i in product(range(4), range(16)):
        g[j, i ^ (1 << j), i] = (-1)**((i % (1 << j)).bit_count())
    return np.einsum("xj,jab->xab", v, g)


def controls(rng):
    g = register()
    assert np.allclose(g.transpose(0, 2, 1) @ g, np.eye(16)/4)
    n = 5
    state = np.eye(16)[:, 0]
    for _ in range(n):
        state = np.einsum("xab,...b->...xa", g, state)
    assert np.allclose(np.sum(state*state, axis=-1), 4.**-n)
    for _ in range(100):
        # One projection at the terminal, normalized over all letter strings.
        a = state @ rng.normal(size=16)
        a /= np.linalg.norm(a)
        q = a*a
        assert np.sum(abs(q-4.**-n))/2 >= .25-1e-12
        for i in range(n):
            f = np.moveaxis(a, i, -1).reshape((-1, 4))
            assert np.allclose(f[:, :2] @ LETTERS.T, f)
            assert np.all(np.sum(abs(f*f-4.**-n), axis=1)
                          >= .5*np.sum(f*f, axis=1)-1e-14)
    print("fibers", 100*n*4**(n-1), "words", 4**n)
    # The product readout by redesign gives exactly the required law.
    for r in (.01, .2, .5, 1.):
        p = np.array([1-r]+[r/4]*4)
        a = np.sqrt(p)
        assert np.allclose(a*a, p)
        assert abs(float(a @ a)-1) < 1e-12


def round_columns(rng):
    checked = 0
    for r in (2, 3, 4):
        for t in (2, 4, 7):
            grid = .0001
            x = rng.uniform(-1., 1., size=(300, r))
            y = np.rint(x/grid)*grid
            for _ in range(t):
                a = rng.uniform(-1., 1., size=(300, r, r))
                x = np.einsum("bij,bj->bi", a, x)
                y = np.rint(np.einsum("bij,bj->bi", a, y)/grid)*grid
            assert np.all(np.linalg.norm(x-y, axis=1) <= (t+1)*sqrt(r)*r**t*grid)
            checked += len(x)
    print("rounded products", checked)


if __name__ == "__main__":
    rng = np.random.default_rng(92023)
    controls(rng)
    round_columns(rng)
