"""Exact integer checks of the two grids and the vertex and vote accounts."""
from math import isqrt
from itertools import product


def ceil_root(m):
    return isqrt(m) + (isqrt(m)**2 < m)


def place(n, z, eta, r):
    if z + r*r <= n:
        u = isqrt(n-z)
        u -= (u-r) % 3
        s = n - u*u
    else:
        u = ceil_root((max(0, z-n)+eta-1)//eta)
        u += (r-u) % 3
        s = n + eta*u*u
    assert u >= 0 and u % 3 == r
    assert z <= s <= z + 6*ceil_root(eta*max(n, z)) + 10*eta
    return s, u


def cover(k, d, c, x, h, t, n):
    eta, j = 2*k+1, 1 << (k//2+1)
    length = j*j + eta
    f = (1-length)**2
    base = 2000*d*4**d
    width = 6*ceil_root(6*c*eta)+10*eta
    assert length > 4*c and 0 <= h < c
    assert c//2+base+width+2 <= x < c and 0 <= n < 5*c
    i = int(h + base + width > x)
    z = max(base, 2*(c-h)+2) if i else base
    r = int(length % 3 == 0 or (length % 3 == 2 and (t-n) % 3 == 2))
    s, u = place(n+i, z, eta, r)
    arg = u if s <= n+i else j*u
    mod = (9 if length % 3 == 1 else 3)*length
    assert (t*f-n) % length == 0
    target = (t-s)*f+i
    w = next(arg+a*length for a in range(mod//length)
             if ((arg+a*length)**2-target) % mod == 0)
    assert (s*f+w*w-t*f-i) % mod == 0
    # The realized side will be large. Check counts at a formal cell number.
    m = (t*f+i) % mod + mod
    half = c*(m-i)+h
    q = s+1
    extra = 2*half-(2*c*m-q)
    successes = c*m-q-(c-1)+1
    assert extra >= 3 and s >= base and 0 <= half-successes <= c-1+x
    return i, s <= n+i, length % 3


def main():
    trials = 0
    for n, z, eta, r in product(range(125), range(125), [1, 5, 13, 65, 201], [0, 1]):
        s, u = place(n, z, eta, r)
        assert (s == n-u*u or s == n+eta*u*u) and s >= z
        trials += 1
    print("grid placements", trials)
    seen = set()
    trials = 0
    for k, d in product(range(54, 74, 2), range(2, 8)):
        eta = 2*k+1
        base = 2000*d*4**d
        b = 1000*(base+eta+1)
        c = 2*b+1
        length = (1 << (k+2))+eta
        width = 6*ceil_root(6*c*eta)+10*eta
        y = base+width+2
        assert y < b and length > 4*c
        for x in (b+y, b+y+1, 2*b-1, 2*b):
            edge = x-base-width
            for h in (0, 1, edge-1, edge, edge+1, x-1, x, x+1, c-2, c-1):
                if not 0 <= h < c:
                    continue
                for n in (0, 1, 2, base-1, base, base+1, c-1, c, 2*c, 4*c, 5*c-1):
                    for t in (n, n+length, n+2*length, n+9*length):
                        seen.add(cover(k, d, c, x, h, t, n))
                        trials += 1
    assert len(seen) == 12
    print("residue lifts and accounts", trials, "branch combinations", len(seen))


if __name__ == "__main__":
    main()
