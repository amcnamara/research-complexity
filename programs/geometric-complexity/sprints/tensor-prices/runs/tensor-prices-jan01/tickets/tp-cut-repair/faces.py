"""Exact mask directions, orientation ties and block cuts for efficient.md."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def mask_fixture(ell, q):
    # r = 6. The zero anchor and each perturbing mask are actual.
    fillers, pool = tuple(range(3, 9)), tuple(range(9, 19))
    pairs = list(combinations(pool, 2))[:4*ell]
    assert len(pairs) == 4*ell
    chosen = [fillers] + [fillers[:4]+ij for ij in pairs+[(1, 2)]]
    assert all(len(set(m)) == 6 and min(m) >= 1 and max(m) <= 18 for m in chosen)
    # Each payload reading and p have an independent direction.
    for j, m in enumerate(chosen):
        for i, e in enumerate(pairs+[(1, 2)], 1):
            assert set(e).issubset(m) == (j == i)
    # c gives mass 1/2 to the uniform law on p=0 and splits 1/2
    # equally over the anchor and the chosen payload masks.
    N = comb(18, 6) - comb(16, 4)
    z = F(1, 2*(4*ell+1))
    ce = F(comb(16, 4)-comb(14, 2), 2*N)+z
    scale = 10000*q*ell**3
    theta = F(1, 32*(2*ell+2))
    old = [(0, 0), (1, 0), (0, 1), (1, 1)]
    new = [(0, 0), (1, 0), (0, F(3, 4)), (1, 1)]
    assert [v for v in old if v[1]-F(v[0], 4) > F(3, 4)] == [(0, 1)]
    # The old witness does switch on the two sides of p=0.
    assert max(old, key=lambda v: v[1]-v[0]*theta) == (0, 1)
    for p in (0, 1, -theta*(2*ell+2)):
        assert all(y+x*p < 1+p for x, y in new[:-1])

    def price(values, p):
        assert len(values) == 4*ell
        delta = [F(a, scale) for a in values]
        # Perturbing a mask moves the same mass off the anchor.
        assert F(1, 2)+z-sum(delta)-p+sum(z+d for d in delta)+p == 1
        assert z-sum(delta)-p > 0 and all(z+d > 0 for d in delta)
        assert all(scale*(ce+d-ce) == a for a, d in zip(values, delta))
        return -1-p/theta-sum(values[3::4])

    return price, -theta*(2*ell+2)


def test(q, ell):
    labels = range(1, 2*q+2)
    strings = list(product(range(1, q+1), repeat=ell))
    M = 4*ell+10
    price, bad = mask_fixture(ell, q)
    assert price([0]*4*ell, bad) > 0  # common face
    for a, b in product(strings, repeat=2):
        data = []
        for j, k in zip(a, b):
            if a == b:
                u, v, w, z = 2*j, 2*j, 1, 2
                dirs = {1, -1}
            elif j == k:
                s = 1 if a > b else -1
                u, v, w, z = 8*j+s, 8*k, 4, 4
                dirs = {s}
            else:
                u, v, w, z = 2*j*M, 2*k*M, M, -4*ell-2
                dirs = {1 if j > k else -1}
            for t, h in ((u, 2*j), (v, 2*k)):
                assert all(2*h*t-h*h*w > 2*i*t-i*i*w for i in labels if i != h)
            triangle = {1: u-v, -1: v-u, 0: w-z}
            assert {s for s, t in triangle.items() if t == max(triangle.values())} == dirs
            data.extend((u, v, w, z))
        guard = price(data, bad if a == b else 0)
        assert guard > 0 and (a != b or guard == 1)
    for j, k, s in product(labels, labels, (-1, 0, 1)):
        for l in range(1, q+1):
            gap = 8*l*l-(4*l*j-j*j)-(4*l*k-k*k)+int(s == 0)
            assert gap == (2*l-j)**2+(2*l-k)**2+int(s == 0)
            assert (gap == 0) == (j == k == 2*l and s != 0)
    for i in range(16, 16*q+1):
        u = F(i, 8)
        chord = max((4*j+2)*u-4*j*(j+1) for j in range(1, q))
        env = max(2*j*u-j*j for j in labels)
        assert chord >= u*u >= env
        assert (chord == env) == (u % 2 == 0)
    print(q, ell, len(strings)**2, 3*len(labels)**2*q)


if __name__ == "__main__":
    print("alphabet, blocks, price tests, block gaps")
    for shape in [(2, 6), (3, 4), (5, 3), (8, 2)]:
        test(*shape)
