"""Rational comparisons and numerical multiscale checks. No measured data."""
from fractions import Fraction as F
from math import sin, asin, sqrt, fsum, isqrt, comb


def response(p, t):
    # Exact cosine recurrence, cos(2 theta) = 1 - 2p.
    c = 1-2*p
    a, b = F(1), c
    for _ in range(t):
        a, b = b, 2*c*b-a
    return (1-a)/(2*t*t*p)


def rational_checks():
    cases = 0
    for B in [64, 81, 100, 128, 256, 512, 1024]:
        h = F(1, 2*B)
        l = h/B
        for t in range(2, B//10+1):
            s = min(1, t*t*h)
            fh, fl = response(h, t), response(l, t)
            assert 1-fh >= s/36
            assert 0 <= 1-fl <= s/72
            assert fl-fh >= s/72
            assert sum((t-j)*j*j for j in range(t)) == t*t*(t*t-1)//12
            u = 1+t % (B//2)
            center = ((B-u)*fh + u*fl)/(2*B)
            # Small active interval even when centered at an exact tie.
            radius = F(3*s, B)
            indices = [v for v in range(B//2+1)
                       if abs(((B-v)*fh + v*fl)/(2*B)-center) <= radius]
            assert F(max(indices)-min(indices), B)*s <= 288*radius
            cases += 1
    return cases


def packets():
    cases = 0
    for bits in range(80, 721):
        n = 2**bits+3
        B = isqrt(n)+1
        m = bits//40
        # Ceiling of n^(4/5) by integer arithmetic.
        a, b = 0, n
        while a+1 < b:
            q = (a+b)//2
            if q**5 >= n**4:
                b = q
            else:
                a = q
        sizes = [b << (4*j+2) for j in range(m)]
        assert sum(sizes) + B + B*(B//2) <= n
        assert B < 2*m*b and m*max(sizes) < B**2
        for u in (0, B//3, B//2):
            assert F(B-u, 2*B) + F(u*B, 2*B**2) + m*F(1, 2*m) == 1
        assert sum(comb(m, k) for k in range(m//4+1))**4 * 3**(4*m) <= 3**m*4**(4*m)
        cases += 1
    return cases


def numeric():
    count = 0
    for bits in [80, 120, 200, 320, 480, 640]:
        B = 2**(bits//2)
        m = bits//40
        high = .5/B
        low = high/B
        for k in range(20, 50):
            t = int(2**(k*bits/100))
            if t > B//10:
                continue
            def loss(p):
                # Subtracting two near-unit responses loses a 2^-65 slope.
                # Use the first two terms of 1 - f for tiny arguments.
                if t*t*p < 1.e-5:
                    return (t*t-1)*p*(1/3 - (2/45)*(t*t-4)*p)
                return 1-sin(t*asin(sqrt(p)))**2 / (t*t*p)
            s = min(1., t*t*high)
            assert loss(high)-loss(low) >= s/72
            # Full range over all words by independent maximization.
            pp = [.5/(m*(1 << (4*bits//5 + 4*j))) for j in range(m)]
            span = fsum(abs(loss(p)-loss(p/4)) for p in pp)
            assert span <= 12*s
            count += 1
    return count


if __name__ == "__main__":
    print("exact oscillation and offset checks", rational_checks())
    print("packet checks", packets())
    print("numerical multiscale widths", numeric())
