"""Check both record estimates with the pin's actual machine filter.

Choose mu = 1/inv and n = exp * inv. In particular, n can be enormous
while log2(S) is a few thousand. Keep B symbolic and round upper bounds
on ratios with a positive 1/B term using a lower bound for B.
"""
from fractions import Fraction as F
from math import isqrt

C = 1 << 16


def group(i):
    return (1 << (2*i+10)) * C*i


def ceil(a, b):
    return (a+b-1)//b


def sample(edge, exp):
    inv = group(edge)**2 // 4096
    n = exp * inv
    d = 4 * inv
    Z = exp << exp
    Q = 1 << ((Z.bit_length()-1)//2 - 8)
    t = isqrt(Q*Q//n)
    H = Q * (Q//t)
    assert 2*t*H >= Q*Q >= t*H and 2*H >= n*t
    assert n-1 > 4*exp
    lower = 1 << (4*exp)
    eps = F(1, lower)
    m = ceil(32*Z, H)
    assert 32*Z <= m*H <= 33*Z

    def included(i):
        return i <= n and (C*i)**13 <= t and group(i)**2 <= n

    assert included(edge) == (exp >= 4096)
    assert not included(edge+1)
    idx = [i for i in range(1, edge+1) if included(i)]
    lost = (n+1)*H*eps
    code = 256*n
    other = F(256*n*n, H)
    missing = d*(H//Q)**2
    conflict = 1
    loads = light = 0
    for i in idx:
        G, j = group(i), C*i
        assert G <= isqrt(n)
        read_limit = F(t, j**12)
        load, rem = divmod(t, j**12)
        assert lower > 2*j**12 and load >= 3*isqrt(n)
        # Exact loads at R-1 and R. For nonzero remainder, the fractional
        # part times B exceeds one even after truncating to a move count.
        actual = (1, 2, 3, isqrt(n), isqrt(n)+1,
                  load + int(rem != 0), load + 1)
        top_loss = top_code = top_other = top_v = 0
        for a in actual:
            loads += 1
            ell = (2*a - 1).bit_length()
            W = j**4*a*H
            V = j**3*W
            copies = V//H
            beta = W//j**2
            threshold = H//(n*j**3)
            u = ceil(32*H, j**3)
            b = G*j**8*a
            h = H//(G*j**4)
            s = H//(j**4*ell)
            assert min(h, s, threshold, beta) >= 2
            assert copies == j**7*a and copies*j**5 <= 2*t
            assert (b*j**4)**2*n <= 16*H*H
            assert j**8*(beta//2)*u >= V*H
            assert u <= W and W <= 2*j**8*a*ell*s
            assert 2*i*W + 256*n*(1+V//Q) <= V//16
            assert 7*V//8 - d*(V//Q)**2//2 >= 3*V//4
            # Each edit or marker difference pays per unit score in its
            # own code branch. The relation has 4 * (2^i)^2 bits.
            assert ((4 << (2*i)) + 2*i + 4) <= G
            assert (b-1).bit_length() + i + 2 <= G*ell
            assert G*(W//b + h)*j**4 <= 2*H
            top_v = max(top_v, V)

            p = min(F(a), read_limit)     # upper bound on p/B
            X = 4*p/W                     # upper bound on X/B
            central = 4*((2*beta+2)+H*p)/W
            heavy = 256*(Z*eps + Q*(eps+X+F(1, V)))
            visits = 2*V*eps + V*(eps+X)/threshold + 2*V*p/(beta*threshold)
            protected = F(1, j*j) + (1+V)*eps
            top_loss = max(top_loss, central+heavy+visits+protected)
            # Illustrative constants for metadata. These are diagnostics,
            # not a derivation of the implicit constants.
            image = s*(i+ceil(3*W, s).bit_length())
            top_code = max(top_code, 256*n*(2+2*threshold) + 64*i*(1+2*u)
                           + 16*i*b + image + 8*G*(W//b+h))

            # Independent count observer in review.md, normalized by B.
            base = F(256*n, H) + 256*n*copies*(2*eps+4*read_limit/W)
            extra = F(0)
            if a*a <= n:
                light += 1
                div = G*j**20*a*a
                assert div <= lower
                small_u = ceil(H, j**4)
                assert 2*G*j**24*small_u >= div*t
                assert (m+2)*W*div < lower
                assert copies*b*j**5 == div
                extra = (F(64*i*(1+2*small_u)+16*i*b+4*G*(W//b+1), H)
                         + 8*copies*i*b*(F(2, div)+3*eps))
            top_other = max(top_other, base+extra)
        lost += top_loss
        code += top_code
        other += top_other
        missing += ceil(3*d*H*top_v, Q*Q)
        conflict += top_v//H
    assert 4*lost < 1 and 16*code <= H and other < F(1, 128)
    assert 4*missing <= H and 2*H*m*conflict < lower
    return len(idx), loads, light


if __name__ == "__main__":
    rows = [sample(k, e) for k in range(1, 5)
            for e in (3072, 4095, 4096, 4097, 5120)]
    print("lengths, indices, loads, light loads", len(rows), *map(sum, zip(*rows)))
