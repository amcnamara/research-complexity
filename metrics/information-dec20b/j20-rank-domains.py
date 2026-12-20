"""Finite checks for tests on recursively represented suffix certificates."""
from fractions import Fraction as F
from itertools import product
from math import sqrt
import numpy as np

BITS = (0, 1)
SIGNS = (-1, 1)


def parity_test():
    # Enumerate all interior suffixes including both final signs.
    count = 0
    delta = F(1, 2)
    for m in range(1, 9):
        for z, x in product(SIGNS, BITS):
            col = [0, 0]
            for w in product(BITS, repeat=m):
                tail = (-1) ** sum(i*j for i, j in zip(w, w[1:]))
                mean = z * delta * tail * (-1)**(x*w[0])
                for y in SIGNS:
                    s = y * tail
                    col[w[0]] += s*(1+y*mean)/2**(m+1)
                    # Signal coordinates after summing child adjoints.
                    for k in BITS:
                        val = sum(F(s*(-1)**(a*(w[0]+k)), 2) for a in BITS)
                        assert val == s*(k == w[0])
                    count += 1
            assert col == [delta*z/2, delta*z*(-1)**x/2]
    assert sum(delta*y*y/4 for a, y in product(BITS, SIGNS)) == delta
    return count


def widths(rng):
    g = np.array([[1, 1], [1, -1]])/sqrt(2)
    for _ in range(512):
        a = rng.normal(size=(2, int(rng.integers(1, 9))))
        center = rng.normal(size=2)
        d = np.linalg.norm(g @ a, axis=1)
        mid = g @ center
        assert np.allclose((mid+d - (mid-d))/2, d)
        assert np.isclose(d @ d, (a*a).sum())
        slack = rng.uniform(0, 0.04)
        next_widths = rng.uniform(size=2)*(d/sqrt(2)+slack)
        assert np.linalg.norm(next_widths) <= np.linalg.norm(a)/sqrt(2)+sqrt(2)*slack


def signed_test():
    # Full indicator and sign coordinates, indexed by old state and fresh letter.
    c = np.zeros((8, 4))
    c[:4, 0] = 0.5
    c[4:7, 1:] = 0.5*np.eye(3)
    c[7, 1:] = -0.5
    a = np.zeros((32, 8, 8))
    for k, (i, j, b) in enumerate(product(range(4), range(4), SIGNS)):
        a[k, i, j] = 0.125
        a[k, 4+i, 4+j] = b*0.125
        for old, z in product(range(4), SIGNS):
            f = np.eye(4)[old]*2
            start = np.r_[f, z*f]
            end = np.r_[np.eye(4)[j]*2, b*z*np.eye(4)[j]*2]
            assert np.array_equal(start @ a[k], (old == i)*end/8)
            assert np.array_equal(start @ c,
                                  [1]+[z*((old == u)-(old == 3)) for u in range(3)])
    assert np.array_equal(c.T @ np.r_[np.zeros(4), np.ones(4)], np.zeros(4))
    return c, a


def policies(rng):
    c, a = signed_test()
    e = np.eye(8)
    signed = e[:, 4:]
    j = np.eye(4)-0.25
    for _ in range(64):
        # Project onto contrasts with an arbitrary oblique complement.
        z = rng.integers(-5, 6, size=4)/4
        o = j + np.outer(j @ z, np.ones(4))
        o *= 1-rng.integers(0, 4)/64
        b = np.zeros((4, 8))
        b[1:, 4:] = 2*o[:3, :]
        b[0, :4] = 0.5
        b[0, 4:] = rng.integers(-3, 4)/4  # arbitrary even contamination
        op = c @ b
        assert np.linalg.norm((np.eye(8)-op) @ c, ord=1) <= 1/18
        assert np.abs(op[4:, 4:]).sum() >= 5
        # Evaluate (3) at two cuts with penalty zero and varying earlier seminorms.
        l = np.vstack((np.eye(8)-op, rng.integers(-3, 4, size=(3, 8))))
        prev = np.abs(l @ signed).sum()
        nxt = np.abs(np.eye(8)[:, 4:]-op @ signed).sum()
        nxt += np.abs(l @ a @ op @ signed).sum()
        assert nxt >= 5*prev/4
    # Add the common sign. Full odd inverse, average even coordinates.
    r = np.column_stack((c, np.r_[np.zeros(4), np.full(4, 0.5)]))
    b = np.zeros((5, 8))
    b[0, :4] = 0.5
    b[1:4, 4:] = 2*j[:3]
    b[4, 4:] = 0.5
    assert np.array_equal(b @ r, np.eye(5))
    assert np.array_equal(np.abs(a @ r @ b).sum(axis=(0, 1)), np.ones(8))


if __name__ == "__main__":
    gen = np.random.default_rng(20261220)
    print(parity_test(), "conditional cells")
    widths(gen)
    policies(gen)
    print("512 width tests, 64 compatible policies, one repaired policy")
