"""Frustrated five-cycle, positive deconvolution, and dense biased blocks."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import numpy as np


def cycle():
    ratios = [Q(10000+i, 10000)**(1 if i != 3 else -1) for i in range(1, 6)]
    n = len(ratios)
    sets = list(product([0, 1], repeat=n))
    z = {}
    for mask in sets:
        use = [i for i in range(n) if mask[i] and mask[(i+1) % n]]
        z[mask] = sum(prod(ratios[i]**(s[i]*s[(i+1) % n]) for i in use)
                      for s in product([-1, 1], repeat=n))/Q(2**n)
        total = prod((ratios[i]+1/ratios[i])/2 for i in use)
        if len(use) == n:
            extra = prod((x-1/x)/2 for x in ratios)
            assert extra < 0
            total += extra
        assert z[mask] == total
    for i in range(n):
        j = (i+1) % n
        mask = tuple(int(q == i or q == j) for q in range(n))
        assert z[mask] > 1
    assert prod(z[tuple(int(j > i) for j in range(n))]/
                z[tuple(int(j >= i) for j in range(n))] for i in range(n)) == 1/z[(1,)*n]
    return len(z)


def smooth(h):
    size = 1 << h
    delta = Q(1, 8*h)
    weight = [delta**d*(1-delta)**(h-d) for d in range(h+1)]
    inverse = [(-1)**d*w/(1-2*delta)**h for d, w in enumerate(weight)]
    g = [Q((a*a+3*a) % 11-5, 1000) for a in range(size)]
    p = max(map(abs, g))
    out = [sum(inverse[(a ^ x).bit_count()]*t for x, t in enumerate(g)) for a in range(size)]
    assert max(map(abs, out)) <= 4*p/3
    for x in range(size):
        values = [size*(1+y/(2*p))*weight[(x ^ a).bit_count()] for a, y in enumerate(out)]
        assert min(values) > 0
        assert 1-2*p+2*p*sum(values)/size == 1+g[x]
        assert 1-2*p+2*p*sum(v*v for v in values)/size <= 1+8*p*size
    return size


def dense(n):
    # Three classes have all cross-class pairs forbidden. One sign is reversed.
    a = 2**-15/n
    tiny = np.array([[1, a, -a], [a, 1, a], [-a, a, 1]])
    G = np.kron(tiny, np.ones((n//3, n//3)))
    D = G.copy()
    for j in range(3):
        D[j*n//3:(j+1)*n//3, j*n//3:(j+1)*n//3] = 0
    assert np.linalg.eigvalsh(tiny).min() > 0
    assert 16*16*abs(D).sum(axis=1).max() <= 1/8
    rng = np.random.default_rng(n)
    for t in (-1, 1):
        w = np.array(list(product([-1, 1], repeat=2)))
        law = np.exp(w@np.array([.7, .2])+t*w.prod(axis=1))
        law /= law.sum()
        mu = law @ (w[:, 0]+t*w[:, 1])
        assert abs(mu) > .01
        signs = rng.choice([-1, 1], size=n)
        words = w[rng.choice(4, size=n, p=law)]
        v = (words[:, 0]+t*words[:, 1]-mu)*signs
        score = t*words.prod(axis=1).sum() - v@G@v/2 + v@D@v/2
        linear = mu*(words[:, 0]+t*words[:, 1]).sum()-n*(1+mu**2/2)
        legal = sum(v[k*n//3:(k+1)*n//3].sum()**2 for k in range(3))
        assert abs(score - (linear - (legal-v@v)/2)) < 1e-9
    return np.count_nonzero(D)//2


if __name__ == "__main__":
    print("partitions, smoothing rows, forbidden edges",
          cycle(), sum(map(smooth, (2, 4, 6, 8))), dense(300))
