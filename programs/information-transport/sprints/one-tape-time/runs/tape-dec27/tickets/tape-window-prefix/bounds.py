"""Check the size arithmetic and the complete-symbol charge of sharpness.md."""
from itertools import product


def constants(ell):
    b, k = 3*ell, 2**ell
    q = 2**b
    n_total, H = b*q, b*(k//2)
    n, w = n_total-H, H//8
    assert 8*w == H and 0 < H < q-k+1 and H*H < n_total
    assert (2*(n_total*n_total+w)+1).bit_length() <= 5*b
    assert (n_total+1).bit_length() <= 3*b
    # Time, signed head, cursor, state including halt, input symbol.
    assert 2*(5*b+5*b+3*b+b+2) <= 32*b
    # Signed tile index, translate, part, visits, endpoint flags.
    assert 5*b+3*b+3*b+5*b+2 <= 32*b
    f = n//H
    assert 4*67*b*(H+n) <= n*H
    assert 4*2*w*f <= n
    # A motion count just below the claimed bound cannot cover n bits.
    m = (n*H-1)//(1072*b)
    assert 67*b*(1+m//w+f)+2*w*f < n


def masks(b, length):
    checked = 0
    for mask in product((0, 1), repeat=length):
        visits = sum(x and (not j or not mask[j-1]) for j, x in enumerate(mask))
        complete = sum(all(mask[i:i+b]) for i in range(0, length, b))
        assert sum(mask) - 2*b*visits <= b*complete <= sum(mask)
        checked += 1
    return checked


if __name__ == '__main__':
    for ell in range(10, 101):
        constants(ell)
    tested = sum(masks(b, (14//b)*b) for b in range(1, 8))
    print('91 parameter choices and', tested, 'ownership masks')
