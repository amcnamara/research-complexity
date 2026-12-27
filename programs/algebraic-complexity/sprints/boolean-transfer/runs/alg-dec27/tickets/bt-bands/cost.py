"""Direct comparison of (16)-(18) with Boolean evaluations of path filters."""
from itertools import product
from math import comb
from random import Random

from allpaths import low_masks, parity, selector


def transfer(q, k, j, u):
    c = [parity(comb(ell, u)*comb(p, ell) for ell in range(u, j))
         for p in range(k)]
    out = [[0]*q for _ in range(q)]
    for w in range(1, k+1):
        if not parity(c[:w]) or not parity(comb(q-w, e-w) for e in range(w, k+1)):
            continue
        for i in range(q):
            out[i][i] ^= parity(c[p]*comb(i, p)*comb(q-1-i, w-1-p)
                                for p in range(w))
            for l in range(i+1, q):
                out[i][l] ^= parity(c[p]*c[z]*comb(i, p)*comb(l-i-1, z-p-1)
                                    * comb(q-1-l, w-1-z)
                                    for z in range(w) for p in range(z))
                out[l][i] = out[i][l]
    return out


def picked(q, cap, pos, mask):
    labels = [i for i in range(q) if mask >> i & 1]
    return sum(1 << labels[i] for i in selector(len(labels), cap, pos))


def brute(q, k, cap, pos):
    out = [[0]*q for _ in range(q)]
    for s in low_masks(q, k):
        v = picked(q, cap, pos, s)
        if v.bit_count() % 2:
            for i, j in product(range(q), repeat=2):
                out[i][j] ^= (v >> i) & (v >> j) & 1
    return out


def matmul(left, right):
    return [[parity(a*b for a, b in zip(row, col)) for col in zip(*right)]
            for row in left]


def chains():
    # Independent local permutations of the tuple order.
    rng = Random(27122026)
    nondiagonal = 0
    for _ in range(72):
        q = rng.randrange(3, 7)
        k = rng.randrange(2, q+1)
        j, t = rng.randint(1, 4), rng.randint(1, 4)
        u, v = rng.randrange(j), rng.randrange(t)
        order = list(range(q))
        rng.shuffle(order)
        left = transfer(q, k, j, u)
        raw = transfer(q, k, t, v)
        right = [[raw[order[i]][order[l]] for l in range(q)] for i in range(q)]
        expected = matmul(left, right)
        direct = [[0]*q for _ in range(q)]
        values = low_masks(q, k)
        for mask in values:
            x = picked(q, j, u, mask)
            if x.bit_count() % 2 == 0:
                continue
            for other in values:
                z = picked(q, t, v, other)
                y = sum(((z >> order[i]) & 1) << i for i in range(q))
                if y.bit_count() % 2 == 0 or (x & y).bit_count() % 2 == 0:
                    continue
                for a, b in product(range(q), repeat=2):
                    direct[a][b] ^= (x >> a) & (y >> b) & 1
        assert expected == direct
        nondiagonal += any(direct[i][l] for i, l in product(range(q), repeat=2)
                           if i != l)
    assert nondiagonal
    print("two-site transfers: 72, with nonzero off-diagonal:", nondiagonal)


if __name__ == "__main__":
    matrices = 0
    for q in range(2, 10):
        for k in range(1, q+1):
            for j in range(1, 7):
                for u in range(j):
                    assert transfer(q, k, j, u) == brute(q, k, j, u)
                    matrices += 1
    print("local transfer matrices:", matrices)
    chains()
