"""Finite checks for balancing and for the one-witness link counts."""
from math import comb, isqrt


def filling(m):
    # Given a count near the middle, verify the ratio used for extra bits.
    # The independent bound depends on the count, never on any old pattern.
    cases = 0
    for w in range(m//2-isqrt(m), m//2+isqrt(m)+1):
        for l in range(m//2+1):
            n = m-l
            largest = comb(n, n//2)
            assert (largest << l) <= 64*comb(m, w)
            for j in range(l+1):
                mass = comb(n, w-j) if 0 <= w-j <= n else 0
                assert mass <= largest
                cases += 1
    return cases


def placement(s):
    D = 16
    n = (2**(D+6)*s)**2
    b = 8*D*n
    k = b+2*D*n+s
    old = b*b+b*s*s+2*D*b*n
    extra = b*b//8
    P = old+extra
    assert P % 2 == 0 and 2*P < 3*b*b
    assert 32*(b//2-(s-1)//2) >= 15*b
    assert 5*P < 16*b*(b//2-(s-1)//2)
    assert n//2+2**D*s-1 <= n//2+isqrt(n)//16
    v = 100*b
    V = 4*v
    assert k <= v
    w = comb(v, 2)//2
    N = comb(V, 2)
    W = comb(V//2, 2)
    c = N//2-2*w
    nonconstant = 2*comb(v, 2)
    # Allow up to v^2 forbidden positions in each count separately.
    assert W-v*v >= b*s
    assert N-W-v*v >= nonconstant-b*s
    assert W-b*s <= c <= N-nonconstant
    assert c+2*w == N//2
    cross = comb(v, 2)-sum(comb((v+i)//3, 2) for i in range(3))
    assert 0 <= w-P//2 <= cross-P


if __name__ == "__main__":
    print("filling cases", sum(filling(m) for m in range(8, 130, 2)))
    for s in range(3, 2004, 2):
        placement(s)
    print("physical sizes", len(range(3, 2004, 2)))
