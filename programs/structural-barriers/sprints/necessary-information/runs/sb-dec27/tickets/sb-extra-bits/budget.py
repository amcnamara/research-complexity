"""Check the growing one-bit example by exact integers. No large box arrays needed."""


def price(d):
    n = 2**d
    ell = 9*n//8
    k = ell*ell
    h = k*ell + k//3
    assert n % 3 == 2 and k % n == k % 3 == 0
    # Minimal p satisfying 2^p >= (h/k)^k.
    num, den = (3*ell+1)**k, 3**k
    p = num.bit_length() - den.bit_length()
    if den << p < num:
        p += 1
    assert den << (p-1) < num <= den << p
    m = n*ell + (n-2)//3
    assert 2*m**k <= 1 << (p + d*k)
    assert h**k > (k-1)**k << p
    assert ell**k <= 1 << p < (ell+1)**k
    z, positive = m, []
    for j in range(d, 0, -1):
        if z >> (d-j) & 1:
            z -= 3**j * 2**(d-j)
            positive.append(j)
        assert z >= 0 and z % 2**(d-j+1) == 0
    count = z//n
    total = count*(k+1) + sum((k//2**j)*3**j for j in positive)
    assert total >= h and (h+ell-1)//ell == k + ell//3
    return ell, k, h, p, count, positive, total-h, ell//3


if __name__ == "__main__":
    print("ell, k, h, p, zero count, positive depths, surplus, block excess", price(9))
