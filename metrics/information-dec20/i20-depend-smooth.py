"""Test the taper near its edges with exact integer arithmetic.

Scale all taper values by R^2. A rectangle starts at z and the two
coordinates can each make any integer displacement in [-2,2].
"""
from itertools import product
from math import isqrt


def test(R):
    def scaled(z):
        return max(1024*R, R*R - z*z)

    edge = isqrt(R*R - 1024*R)
    sites = set(range(-9,10))
    for x in (R, -R, edge, -edge, R//2, -R//2, 2*R, -2*R):
        sites.update(range(x-18, x+19))
    direct = near = 0
    for z in sites:
        T = scaled(z)
        values = {i:scaled(z+i) for i in range(-4,5)}
        assert all(abs(values[i]-T) <= 2*R*abs(i) for i in values)
        if T <= 1032*R:
            # Global mixed log bound 4, including tails and kink.
            assert 4*T*T <= 4*1032**2*R**2
            near += 1
            continue
        assert min(values.values()) > 1024*R
        assert 2*min(values.values()) >= T
        for i,j,k,l in product(range(-2,3),repeat=4):
            a,b,c,d = z+i+k,z+i+l,z+j+k,z+j+l
            # Only two alternatives at distance at most two from each other
            # can come from one actual replacement in the raw channel.
            if abs(i-j)>2 or abs(k-l)>2:
                continue
            P = scaled(a)*scaled(d)
            Q = scaled(b)*scaled(c)
            assert P-Q == -(b-a)*(c-a)*(2*R**2+a*d+b*c)
            assert abs(P-Q) <= 16*R**2
            # |log(P/Q)| <= |P-Q|/min(P,Q), without numerical logs.
            assert 2*T*T*abs(P-Q) <= 128*R**2*min(P,Q)
            direct += 1
    return direct,near


if __name__ == "__main__":
    counts = [test(x) for x in (1024,1032,1033,1100,1501,2048,4097,10**6,10**12)]
    print("interior rectangles and edge anchors:", *(sum(v) for v in zip(*counts)))
