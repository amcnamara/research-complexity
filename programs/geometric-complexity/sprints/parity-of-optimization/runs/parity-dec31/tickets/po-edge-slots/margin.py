"""Worst trial size on the planar control at the published scale."""
from itertools import product

# In triangle.py take a,b as price inputs of the chart. Each of
# the two five-term forms uses four additions. There are four maxima.
D, S, M = 2, 12, 4
B = 2**(S+2)
T = B**3
K = 12*(1+D*B*T)+1
LIMIT = D*2**M


def test():
    strict = 0
    for a, b in product(range(-LIMIT, LIMIT+1), repeat=2):
        scores = (0, a, b)
        if scores.count(max(scores)) != 1:
            continue
        strict += 1
        u, t = max(0, 3*a+2*b), max(2*a+3*b, a)
        v = max(t, b)
        gaps = (-(3*a+2*b), a+3*b, t-b, u-v)
        largest = max(16*max(abs(a), abs(b)), *(2*abs(z) for z in gaps))
        assert largest <= 16*2**(S-M)*max(abs(a), abs(b))
        assert 3*largest*(1+T) < 2*K
        win = scores.index(max(scores))
        for sign in (-1, 1):
            shifted = (0, K*a+sign*largest, K*b+sign*largest*T)
            assert shifted.count(max(shifted)) == 1 and shifted.index(max(shifted)) == win
    assert strict == (2*LIMIT+1)**2-3*LIMIT-1
    print("box radius", LIMIT, "strict prices", strict, "extreme displacements", strict*2)


if __name__ == "__main__":
    test()
