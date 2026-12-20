"""Independent triangle-free controls. Python 3.13, NumPy for the SVD only."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import numpy as np


def gain(n, edges):
    # One scalar per pair carries all edges. Integer numerator for u=(z+s)/2.
    score = absolute = 0
    rows = [0]*n
    for i, j, w in edges:
        rows[i] += w*w
        rows[j] += w*w
    for z in product((-1, 1), repeat=n):
        h = [0]*n
        for i, j, w in edges:
            h[i] += w*z[j]
            h[j] += w*z[i]
        u2 = [x+int(y > 0)-int(y < 0) for x, y in zip(z, h, strict=True)]
        score += sum(w*u2[i]*u2[j] for i, j, w in edges)
        absolute += sum(map(abs, h))
    return F(score, 4 << n), F(absolute, 4 << n), rows


def signed_cycle():
    m = 2
    edges = [(i, j, (-1)**(i*j+i//m) * (1 << (110*(i//m))))
             for i in range(7*m) for j in range(7*m)
             if (j//m-i//m) % 7 == 1]
    score, target, rows = gain(7*m, edges)
    assert score == target
    assert 48*score**2 >= sum(isqrt(v)+1 for v in rows)**2
    print("signed 7-cycle blowup, configurations, gain above 2^660",
          1 << (7*m), float(score/(1 << 660)))
    wrong, expected, _ = gain(3, [(0, 1, -1), (1, 2, -1), (2, 0, -1)])
    assert wrong == F(9, 16) and expected == F(3, 4)
    print("triangle actual vs disjoint-neighborhood formula", wrong, expected)


def hub():
    # At every ordinary removal the hub is strictly weaker than the pivot.
    sizes = [1 << k for k in range(2000, 0, -125)]
    incoming = F()
    for i, size in enumerate(sizes):
        assert 16*sum(x*x for x in sizes[i:]) < 25*size*size
        d = F(1, 5*size)
        incoming += (4*size*d)**2
        assert (3*size*d)**2+(4*size*d)**2 == 1
        if incoming >= 4:
            break
    assert i+1 == 7 and incoming == F(112, 25)
    print("forced hub after pivots, incoming", i+1, incoming)


def trace():
    # Exact quotient on constant parts, with remaining singular values zero.
    part = np.array([2, 4, 6, 0, 1, 3, 5])
    a = np.triu(np.isin((part[:, None]-part[None, :]) % 7, [1, 6])).astype(float)
    b = a/np.sqrt(np.maximum(a.sum(1, keepdims=True), 1))
    for k in range(5):
        m, T = 10*4**k, 4*2**k
        B = np.sqrt(m)*b
        u, s, v = np.linalg.svd(B)
        assert s[0] > T > s[1] and np.trace(B) == 0
        H = s[0]*np.outer(u[:, 0], v[0])
        assert .095 < np.trace(H)/np.sqrt(m) < .096
        assert np.linalg.norm(B-H, 2) < T
        assert np.isclose(sum(s*s), 4*m)
    print("retained trace / sqrt(m)", np.trace(H)/np.sqrt(m))


if __name__ == "__main__":
    signed_cycle()
    hub()
    trace()
