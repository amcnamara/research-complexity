"""Exact arithmetic checks for i20-value.md. No numerical optimization."""

from fractions import Fraction as F
from itertools import product
from math import comb


def large_parameters():
    # Work in integer units of 1/K for b,p,u. Include the onset of m=2.
    cases = 0
    for n in (16, 17, 18, 20, 30, 60, 100):
        r = 2**n
        k = r*r
        threshold = 1024*n*r
        stride = 4*threshold
        assert threshold <= k//4
        # exp(1) > 2. Bound both tail terms in the note from above.
        assert F(2*r, 2**(16*n)) + F(2*r*r, 2**(128*n)) <= F(1, r**4)
        for t in (1, threshold-1, threshold, threshold+1, 2*threshold-1,
                  2*threshold, k//2):
            u = max(t, threshold)
            active = 2*u
            assert 0 < active <= k
            for z in {1, active-1, active, min(k, active+1), k}:
                m = 1 + z//stride
                assert 1 <= m <= r
                assert z <= m*stride
                if z > active:
                    continue
                if m > 1:
                    assert t > threshold
                    assert 2048*n*(m-1)*r <= t
                # Endpoints of the ordinary interval, rounded to hit counts.
                for hits in (max(0, (4*t-u+4*r-1)//(4*r)), (4*t+u)//(4*r)):
                    b = hits*r
                    assert 4*abs(b-t) <= u
                    noise = 0 if m == 1 else t//2
                    assert 0 <= b - noise <= b + noise <= active
                    cases += 1
        # Why a=2p without the floor fails, even for ordinary states.
        assert 4*(r-1) <= threshold and r > 2
    print(cases, "active endpoint checks including singleton regression")


def small_tables():
    # Toy list law, not the asymptotic parameters. Exact enumeration over
    # event hit counts is equivalent to word enumeration for this question.
    r, k = 8, 16
    reveal = F(1, 2)
    rows = overrides = clips = 0
    for t in range(1, k//2+1):
        p = F(t, k)
        u = max(p, F(1, 4))
        a = 2*u
        b = [F(i, r) for i in range(r+1)]
        mass = [comb(r, i)*p**i*(1-p)**(r-i) for i in range(r+1)]
        assert sum(mass) == 1
        for x in b:
            g = raw = 0
            for z in range(1, k+1):
                m = 1 + int(z > 8) + int(z > 14) + 2*int(z == 16)
                for counts in product(range(r+1), repeat=m-1):
                    weight = F(1, k*m)
                    for i in counts:
                        weight *= mass[i]
                    for pos in range(m):
                        words = [b[i] for i in counts]
                        words.insert(pos, x)
                        h = (p + sum(v-p for v in words))/a if z <= a*k else F(0)
                        raw += weight*h
                        outlier = next((v for v in words if 4*abs(v-p) > u), None)
                        if outlier is not None:
                            answer = outlier
                            overrides += 1
                        else:
                            answer = min(1, max(0, h))
                            clips += int(h != answer)
                        g += weight*answer
            assert raw == x
            correction = p + (1-reveal)*(x-g)/reveal
            assert 0 <= correction <= 1
            assert (1-reveal)*g + reveal*correction == (1-reveal)*x + reveal*p
            rows += 1
    assert overrides and clips
    print(rows, "toy conditional means repaired,", overrides, "overrides,", clips, "clips")


if __name__ == "__main__":
    large_parameters()
    small_tables()
