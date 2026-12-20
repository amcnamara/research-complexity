"""Check the sparse-intersection compression on explicit small tables."""
from fractions import Fraction as F
from itertools import product
from math import pi
import numpy as np


def tilt():
    for d in range(2, 12):
        p = F(1, d)
        for k in range(51):
            z = F(k, 50)
            b = p*p*(1-z)
            a = p*(1-p*z)
            g = 1-p*p*z
            assert b*g-a*a == -p*p*(1-p)**2*z
    for m in range(4, 512):
        assert F(3, 1024)**m/(32768*(1+m)) >= F(1, 2)**(16*m)
    print("510 rational tilt identities and 508 tail estimates passed")


def explicit(m, h):
    p = h**-.5
    words = np.array(list(product((0., 1.), repeat=m*h)))
    weights = np.prod(np.where(words == 1, p, 1-p), axis=1)
    random_index = weights[:, None]*words/p
    mixture = (np.outer(weights, weights) + p*p*random_index @ random_index.T)/(1+m)
    f = np.outer(weights, weights)*(1+words @ words.T)/(1+m)
    assert abs(f.sum()-1.) < 1.e-12 and np.sum(abs(mixture-f)) < 1.e-12
    contrasts = np.linalg.qr(np.diff(np.eye(h), axis=0).T)[0]
    vec = np.ones((len(words), 1))
    for row in range(m):
        terms = words[:, row*h:(row+1)*h] @ contrasts / np.sqrt(p*(1-p))
        vec = (vec[:, :, None]*terms[:, None, :]).reshape(len(words), -1)
    vec *= np.sqrt(weights[:, None])
    size = (h-1)**m
    assert np.linalg.norm(vec.T @ vec - np.eye(size)) < 1.e-12
    compressed = vec.T @ np.sqrt(f) @ vec
    # Independent integral using t=exp(u).
    u = np.arange(-90., 8., .025)
    t = np.exp(u)
    z = -np.expm1(-t)
    g = 1-p*p*z
    lam = np.exp(-t-u/2)*(p*(1-p)*z*g**(h-2))**m
    lam = np.sum(lam)*.025/(2*np.sqrt(pi*(1+m)))
    residual = np.linalg.norm(compressed - (-1)**(m+1)*lam*np.eye(size))
    assert residual < 1.e-12
    assert lam > (p/16)**m/(128*np.sqrt(m+1))
    sv = np.linalg.svd(np.sqrt(f), compute_uv=False)
    assert sv[size-1] >= lam - 1.e-12
    assert np.sum(sv[size//2:]**2) >= size/2*lam**2 - 1.e-14
    print(f"m={m} h={h} size={size} scalar={(-1)**(m+1)*lam:.8g} residual={residual:.3g}")


if __name__ == "__main__":
    tilt()
    for m, h in ((1, 6), (2, 4), (3, 3), (4, 2)):
        explicit(m, h)
