"""Check real net frames exactly, determinant bounds numerically."""
from math import log1p, log, sqrt
import numpy as np


def mul(a, b, q):
    """Field product for the four finite affine planes tested."""
    modulus = {2: 0b11, 4: 0b111, 8: 0b1011, 16: 0b10011}[q]
    p = 0
    while b:
        if b & 1:
            p ^= a
        a <<= 1
        if a & q:
            a ^= modulus
        b >>= 1
    return p


def plane(q):
    walsh = np.array([[(-1)**((i & x).bit_count()) for x in range(q)]
                      for i in range(q)], dtype=np.int16)
    blocks = []
    for m in range(q+1):
        b = np.zeros((q*q, q*q), dtype=np.int16)
        for j in range(q):
            sites = [j*q+x if m == q else x*q+(mul(m, x, q) ^ j)
                     for x in range(q)]
            b[j*q:(j+1)*q, sites] = walsh
        assert np.array_equal(b @ b.T, q*np.eye(q*q, dtype=np.int16))
        for other in blocks:
            assert np.all(abs(b @ other.T) == 1)
        blocks.append(b)
    return np.vstack(blocks)


def g(t):
    return log1p(t)/t if t else 1.


def check(v, q, c):
    s = len(v)
    G = (v @ v.T)/q
    assert np.all(np.diag(G) == 1)
    assert np.max(abs(G-np.eye(s))) <= c
    ell = np.linalg.eigvalsh(G)
    L = np.log1p(ell).sum()
    local = sum(g(t) for t in np.sum(G*G, axis=1))
    assert s*g(1+(s-1)*c*c)-1e-9 <= local <= L+1e-9
    assert L <= s*g(s/(q*q))+1e-9
    eps = 1/32768
    H = G*(1-eps)+eps*np.eye(s)
    eig = np.linalg.eigvalsh(H)
    assert min(eig) >= eps-1e-9
    assert np.log1p(eig).sum() <= min(L+eps*s,
        s*g(s/(q*q))+sum(eig[:max(0, s-q*q)]))+1e-9


if __name__ == "__main__":
    rng = np.random.default_rng(20261220)
    total, tests = 0, 0
    for q in (2, 4, 8, 16):
        V = plane(q)
        m = len(V)
        total += m*(m-1)//2
        for s in sorted({1, q*q-1, q*q+3, min(m, 2*q*q+7)}):
            pick = rng.choice(m, s, replace=False)
            check(V[pick], q, 1/q)
            tests += 1
    print(total, "exact off-diagonal pairs,", tests, "irregular restrictions and tails")
    # Near the threshold, avoid building exponential-size matrices.
    for k in (4, 16, 64, 256):
        s = 2.**(3*k)
        c = log(k)/sqrt(s)
        q = 2
        while q < 1/c or q**3 < s:
            q *= 2
        t = s/(q*q)
        assert 1/q <= c and t >= min(s/4, s*c*c, 2.**k)/4
        assert g(1+(s-1)*c*c) <= g(t)
        print("log2(s)", 3*k, "interval", g(1+(s-1)*c*c), g(t))
    for k in (2, 8, 64, 1024):
        c = 1/sqrt(k)
        # One k^2 clique and k cliques of k. Compare to a single large clique.
        local = (g(1+(k*k-1)*c*c)+g(1+(k-1)*c*c))/2
        assert local >= g(2)/2 and local >= g(1+(2*k*k-1)*c*c)
