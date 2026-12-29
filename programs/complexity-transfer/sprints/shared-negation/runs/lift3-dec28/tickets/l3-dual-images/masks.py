"""Finite Boolean and index identities for the transfer. No matrix search."""
from itertools import product


def weights():
    checked = 0
    for n in list(range(1, 50)) + [63, 64, 65, 127, 255, 256, 257]:
        for g in range(1, n+1):
            D = 1+n//g
            k = (D-1).bit_length()
            assert D <= 2**k < 2*D
            for x in range(n+1):
                layer = [1]
                for h in range(k):
                    half = 1 << (k-h-1)
                    right = [p and x >= (2*j+1)*half*g for j, p in enumerate(layer)]
                    left_select = not any(right)  # one shared NOT
                    layer = [v for p, r in zip(layer, right) for v in (p and left_select, r)]
                assert sum(layer) == 1 and layer[x//g]
                p = sum(flag*(n-j*g) for j, flag in enumerate(layer))
                assert n <= p+x < n+g and 0 <= p <= n
                checked += 1
        for k in range(n.bit_length()+2):
            w = 1 + (n >> k)
            assert n < (1 << k)*w and 1+n//w <= 1 << k
    print("selector paths", checked)


def ports():
    # One local equation at a four-regular vertex. The addressed edge
    # basis elements cancel in pairs for every coherent assignment.
    legal = 0
    for c, z, table in product(range(2), range(16), range(256)):
        picked = sum(1 << (2*i+((z >> i) & 1)) for i in range(4))
        if (table & picked).bit_count() % 2 == c:
            column = (picked << 1) | c
            functional = (table << 1) | 1
            assert (functional & column).bit_count() % 2 == 0
            legal += 1
    assert all((1 << s) ^ (1 << s) == 0 for s in range(8))
    print("covering stars", legal)


def dual():
    # All linear images of 2-bit row parameters in four ordinary bits and
    # a mark. Evaluate the OR of support ANDs and its gatewise dual,
    # retaining both empty-family and empty-term conventions.
    n = 4
    full = (1 << n)-1
    counts = [0, 0]
    for a, b in product(range(2 << n), repeat=2):
        words = {0, a, b, a ^ b}
        rows = [r & full for r in words if r > full]
        for T in range(1 << n):
            X = full ^ T  # mathematical disabled mask, only for comparison
            on_disabled = any(all(X >> i & 1 for i in range(n) if y >> i & 1)
                              for y in rows)
            on_enabled = all(any(T >> i & 1 for i in range(n) if y >> i & 1)
                             for y in rows)
            expected = any(all(((row & z).bit_count() ^ (row >> n)) % 2 == 0
                               for row in (a, b)) for z in range(1 << n) if z & T == z)
            assert on_enabled == expected and on_disabled != expected
            counts[expected] += 1
    print("dual negative and positive", *counts)


def coverage():
    cases = 0
    for ell in list(range(16, 49)) + [64, 100, 256, 512, 1024]:
        P = 1 << ell
        M = 16*P
        for g in range(16, ell+1):
            m, s = M+2*g, M-1-g
            assert m-s == 3*g+1
            assert s+1 == M-g and M-1-m+s+2 == M-3*g
            for a in (P, P-g+1):
                K = M-a-g
                F = 2*M-2*P-g-K
                assert m-K <= P+3*g and K > M//3
                assert m-K-F == -M+2*P+3*g
                assert M//3+m-K-F < -g-1
                assert M//3-K < -g-1 and K-m <= -g
            assert 2*((P//g)+1) >= 1+(2*P)//g
            cases += 1
    print("dimension checks", cases)


if __name__ == "__main__":
    dual()
    ports()
    weights()
    coverage()
