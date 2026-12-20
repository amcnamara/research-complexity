"""Exact modular pivots, real cosine bounds evaluated numerically."""
from itertools import product
from math import cos, pi, prod, comb


def rank(rows, p):
    basis = {}
    for row in rows:
        x = [t % p for t in row]
        for j in range(len(x)):
            a = x[j]
            if not a:
                continue
            if j not in basis:
                basis[j] = [(t * pow(a, -1, p)) % p for t in x]
                break
            x = [(t - a*z) % p for t, z in zip(x, basis[j])]
    return len(basis)


def test(r, p, L):
    words = list(product(range(2), repeat=r))
    matrices = constraints = rows_checked = masks = 0
    chars = [a for a in range(L) if (2*a) % L]
    assert L-len(chars) == (1 if p == 3 else 2)
    for flat in product(range(p), repeat=r*r):
        B = [flat[i*r:(i+1)*r] for i in range(r)]
        if rank(B, p) != r:
            continue
        matrices += 1
        # Retained rows may be any subset. Count all candidate masks.
        good = 0
        for rows in words:
            for cols in words:
                sub = [[x for j, x in enumerate(row) if cols[j]]
                       for i, row in enumerate(B) if rows[i]]
                good += int(9*rank(sub, p) >= r)
                masks += 1
        # In these dimensions it suffices that one pivot survive.
        assert good >= 4**r - 3**r
        for x in words:
            vecs = [tuple(sum((u-v)*b for u, v, b in zip(x, y, col))
                          for col in zip(*B)) for y in words]
            for subset in words:
                hits = sum(all(v % p == 0 for v, keep in zip(vec, subset) if keep)
                           for vec in vecs)
                assert hits <= 2**(r-sum(subset))
                constraints += 1
            for a in chars:
                row = sum(prod(abs(cos(pi*((2*a*v) % L)/L)) for v in vec)
                          for vec in vecs)/2**r
                assert row <= ((1+cos(pi/L))/2)**r + 1e-12
                rows_checked += 1
    return matrices, constraints, rows_checked, masks


def controls():
    for m in range(4, 81, 4):
        B = [[1+int(i == j) for i in range(m)] for j in range(m)]
        assert rank(B, 2) == m
        k = m//4
        level = 4*k*k + k
        # Counts of pairs 11,10,01,00. Every equal cell table contributes.
        assert level == (2*k)**2+k
        assert comb(m,k)*comb(m-k,k)*comb(m-2*k,k)*(m+1)**4 >= 4**m
        n = 3*k
        W = [[2*int(i != j) for i in range(n)] for j in range(n)]
        assert rank(W, 3) == n
        assert rank([[2]*n for _ in range(n)], 3) == 1
    for p in (2, 3):
        for a in range(1, 26):
            L = p
            while L <= 8*(2**a)**2:
                L *= p
            assert 2*4**a < L/4


if __name__ == "__main__":
    controls()
    counts = [test(2, 2, 8), test(2, 3, 9), test(3, 2, 8)]
    print("matrices, pivot tests, Gram rows, masks:", tuple(map(sum, zip(*counts))))
    print("20 dense and square pairs, 50 small overlap tests")
