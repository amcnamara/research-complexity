"""Exact checks of both Chebyshev inequalities and the three-class charge."""
from fractions import Fraction as F
from itertools import product

def polys():
    total = 0
    for m in list(range(1,65)) + [80,96,128,192,256]:
        cap = (m+1)**2//48
        if not cap:
            continue
        for z in range(cap+4):
            # v_j = cap**j U_j(1-z/cap)
            v, prev = 1, 0
            for _ in range(m):
                prev, v = v, 2*(cap-z)*v - cap*cap*prev
            scale = cap**m
            assert v*v - 2*(cap-z)*v*prev + (cap*prev)**2 == scale**2
            square = F(v, scale*(m+1))**2
            lower, upper = 1-square, 1+(z-1)*square
            assert lower <= int(z != 0) <= upper
            if z <= cap:
                assert upper-lower <= F(1,48)
            total += 1
    return total

def classes():
    # Three equivalence relations on eight equally likely points.
    # A class is flagged exactly when it contains a point of the tail.
    groups = [
        [0x0f,0xf0], [0x33,0xcc], [0x55,0xaa],
    ]
    cases = 0
    for good,bad in product(range(256),repeat=2):
        if good & bad:
            continue
        x = F(good.bit_count(),8)
        y = F(bad.bit_count(),8)
        union = 0
        for classes in groups:
            flag = sum(mask for mask in classes if mask & bad)
            assert F(flag.bit_count(),8)/4 <= y
            union |= flag
        g = F((good & union).bit_count(),8)
        assert g*g/4 <= 3*x*y
        cases += 1
    assert F(2,3)-F(1,3)-F(1,12)-F(3,48) == F(3,16)
    assert F(3,16)**2/3 == F(3,256)
    return cases

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("polynomial counts",polys(),"success and tail sets",classes())
