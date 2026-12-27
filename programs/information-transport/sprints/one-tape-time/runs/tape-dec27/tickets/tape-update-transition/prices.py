"""Check the numeric conditions for the record argument with exact integers."""


def price(ell, g, b, D):
    B, k = 3*ell, 2**ell
    q = 2**B
    K, N = k*B, q*B
    n, h, p = N-K//2, K//16, D*b
    w = h//(64*g)
    assert 1 <= b <= K and 16*h == K and h < q-k+1
    assert w >= 1 and 128*g*w >= h and 64*g*w <= h
    assert 2*(N*N+w)+1 <= 2**(5*B)
    assert 2+N*N+n <= 2**(5*B) and N+1 <= 2**(3*B)
    assert 2*N**10 <= 2**(32*B)
    assert 2*(3*h) <= k*B
    T = w*n//(8*(64*B+2*p))
    assert T <= N*N
    X, F = T//w, n//h
    charges = 64*B*(1+F), (64*B+2*p)*X, 2*g*w*F
    assert all(8*amount <= n for amount in charges)
    assert 2*sum(charges) < n
    if b >= 2*B:
        r = B * 2**((b//(2*B)).bit_length()-1)
        assert B <= r and 2*r <= b < 4*r
        assert (K//2) % r == (N-K) % r == 0
        assert (K//r).bit_length() <= r and ((N-K)//r).bit_length() <= r
    return T//n, T//N, 1000*(N+K*K)//N


def main():
    cases = 0
    for ell in (16, 17, 20, 24, 32, 64, 128, 256):
        B = 3*ell
        K = 2**ell*B
        widths = {1, K//3, K//2, K}
        for j in range(ell+1):
            widths.update(b for b in (B*2**j+d for d in (-1, 0, 1)) if 0 < b <= K)
        for g in (1, 8, 17, 64):
            for D in (8*g, 16*g):
                for b in widths:
                    price(ell, g, b, D)
                    cases += 1
    print('budget cases', cases)
    print('ell=32, g=8, b=2B, D=64. Floors of T/n, T/N, 1000(N+K^2)/N',
          price(32, 8, 192, 64))


if __name__ == '__main__':
    main()
