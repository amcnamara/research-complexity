"""Exact rank-one records. Every row and every column is built separately."""
from fractions import Fraction
from itertools import product

D, T, M, U = 2, 2, 2, 3
P = (1, 2)  # path, in mask coordinates
K = 2 * D + 2 * U + 1
LENGTH = 3 * K * D
BITS = range(D)
STAGES = range(T)
PAYLOAD = range(M)


def bit(a, i):
    return (a >> i) & 1


def weight(h, j):
    # The example takes cumulative steps with multiplier 3.
    return (M + 1) * h + j


def cell(mask, x, y, u, j):
    q = (mask & x).bit_count() - u
    return 2 * q * q if j == M else q * (q + 1 - 2 * bit(y, j))


def price(h, A, j, g, p, kind):
    """Twice the price on one segment of unit length at stage g."""
    delta, gamma = {
        "register": (1 - 2*p, 4 - 4*p),
        "cycle": (2 - 4*p, 8 - 8*p),
        "red": (2 - 8*p, 8 - 16*p),
        "high": (1 - 4*p, 4 - 8*p),  # highest weight is 2
    }[kind]
    lam = lambda k: 3 ** (weight(h, j) - weight(g, k)) if weight(g, k) <= weight(h, j) else 0
    return sum(lam(k) for k in PAYLOAD) * delta + lam(M) * gamma


def row(h, A, j, kind):
    """Includes old interval along the first stage's first RED direction."""
    R = {}
    off = A != P[h]
    end = weight(h, j)
    for g in range(h+1):
        mask = P[g] if g < h else A
        for k in range((M if g < h else j) + 1):
            w = 3 ** (end - weight(g, k))
            R["stage", g, k, g == h and off] = w
    c = sum(3 ** (j-k) for k in PAYLOAD if k <= j) + 2 * (j == M)
    debit = c*K if off else 0
    old = price(h, A, j, 0, bit(A if h == 0 else P[0], 0), "red")
    R["old", int(old < 0)] = abs(old)
    for g in range(h+1):
        mask = P[g] if g < h else A
        for i in BITS:
            p = bit(mask, i)
            slope = price(h, A, j, g, p, kind)
            assert (1-2*p)*slope > 0
            W = LENGTH * abs(slope)
            R["plain", g, i, p] = W
            if not off:
                R["on", g, i, p] = W
            elif g < h:
                R["first", g, i] = W - debit*D
                R["other", g, i] = W
            else:
                R["equal", h, i, p] = W - debit
                R["earlier", h, i, p] = W
                R["refund", h, i, p] = debit
                for k in BITS:
                    R["data", i, p, k, bit(A, k)] = c
                R["code", i, p] = c
                R["register", i, p, h] = 2*c
                for k in PAYLOAD:
                    if k <= j:
                        R["payload", i, p, k] = 3 ** (j-k)
                R["close", i, p] = 2 * (j == M)
    if off:
        R["later", h] = sum(R["plain", h, i, bit(A, i)] for i in BITS
                            if bit(A ^ P[h], i)) - D*debit
    assert min(R.values()) >= 0
    return R, old


def column(B, endpoint, word):
    V = {("old", 1-endpoint): 1}
    if word is None:
        for g in STAGES:
            for i in BITS:
                V["plain", g, i, 1-bit(B[g], i)] = 1
        return V
    x, y, u = word
    diff = [(g, i) for g in STAGES for i in BITS if bit(B[g] ^ P[g], i)]
    first = diff[0] if diff else (T, 0)
    l = first[0]
    C = B[l] if l < T else 0
    b = (C & x).bit_count()
    for g in STAGES:
        for k in range(M+1):
            for off, mask in ((False, P[g]), (True, C)):
                V["stage", g, k, off] = cell(mask, x, y, u[g], k)
        V["later", g] = int(l > g)
        for i in BITS:
            p = 1-bit(B[g], i)
            V["on", g, i, p] = 1
            if (g, i) in diff:
                V["first" if (g, i) == first else "other", g, i] = 1
            if l <= g:
                V["equal" if l == g else "earlier", g, i, p] = 1
            if l != g:
                V["refund", g, i, bit(C, i)] = 1
    for i in BITS:
        p = 1-bit(C, i)
        s = (2*p-1)*bit(x, i)
        for k in BITS:
            for t in (0, 1):
                V["data", i, p, k, t] = 1+s*t*bit(x, k)
        V["code", i, p] = D+s*b
        for g in STAGES:
            V["register", i, p, g] = U-s*u[g]
        for k in PAYLOAD:
            V["payload", i, p, k] = 1+s*(1-2*bit(y, k))
        V["close", i, p] = 1
    assert min(V.values()) >= 0
    return V


def check():
    rows = []
    for h, A, j in product(STAGES, range(2**D), range(M+1)):
        masks = P[:h] + (A,)
        for kind in ("register", "cycle", "red", "high"):
            r, old = row(h, A, j, kind)
            rows.append((h, j, masks, kind, r, old))
    count = 0
    for B in product(range(2**D), repeat=T):
        for endpoint in (0, 1):
            tests = []
            for h, j, masks, kind, r, old in rows:
                val = old*endpoint - min(0, old)
                for g, a in enumerate(masks):
                    for i in BITS:
                        v = price(h, a, j, g, bit(a, i), kind)
                        val += LENGTH * (v*bit(B[g], i) - min(0, v))
                tests.append((h, j, masks, r, val))
            words = product(range(2**D), range(2**M), product(range(U+1), repeat=T))
            for word in (None, *words):
                V = column(B, endpoint, word)
                for h, j, masks, r, val in tests:
                    expected = val
                    if word is not None:
                        x, y, u = word
                        for g, a in enumerate(masks):
                            for k in range((M if g < h else j)+1):
                                expected += 3**(weight(h, j)-weight(g, k))*cell(a, x, y, u[g], k)
                    actual = sum(v * V.get(key, 0) for key, v in r.items())
                    assert actual == expected, (h, j, masks, B, word, actual, expected)
                    count += 1
    print("Joined entries, four variants:", count)


def controls():
    for n in range(2, 18):
        for a, expected in ((1, 1), (0, Fraction(1, n)),
                            (Fraction(1, n), Fraction(1, n) + Fraction(n-1, n**3))):
            energy = sum(1 if i == j else min(1, a*a)
                         for i, j in product(range(n), repeat=2)) * Fraction(1, n*n)
            assert energy == expected
        assert energy <= Fraction(2, n)
    # Duplication price plus each disjointness perturbation, all ordered segments.
    for n in range(4, 13):
        k = n//2
        for A in range(1, 2**k):
            for r, i, scale in product(range(n), range(n), (1, 2, 4, 8)):
                if i == r:
                    continue
                slope = 1 - 2*scale*int(i == (r ^ 1))
                pert = -int(r < k*2 and r%2 == 0 and bit(A, r//2))
                if r%2 == i%2 == 0 and max(i, r) < 2*k:
                    pert += 2*scale * bit(A, i//2)*bit(A, r//2)
                assert (20*slope + pert)*slope > 0
    print("Energy controls through 17 and duplicate-face signs through 12 passed.")


if __name__ == "__main__":
    controls()
    check()
