"""Exact controls for layer.md. No input other than the specified examples."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def positive(a, b, c):
    """a + b*l + c*choose(l,2) is positive on the real line."""
    return c > 0 and (b-c/2)**2 < 2*c*a


def layer(p, b, *, dense=False):
    r, s = (p, p//3) if dense else (p*p, p//256)
    f = 2*r-1
    t = F(1, 2**b) if b else F(0)
    den = 2*s*s-1
    d = F(2*r*(2*s-1), den)
    u = F(4*r*(r-1), den)
    signed = {(1, 0): F(1, 2)+t*(d-1), (1, 1): F(1, 2)-t*d,
              (0, 0): t*(1-d+u/2), (0, 1): t*(d-u), (0, 2): t*u/2}

    def mean(g):
        return sum(w*g(a, j, r-a-j) for (a, j), w in signed.items())

    assert sum(signed.values()) == 1
    if not b:
        assert min(signed.values()) == 0
    assert mean(lambda a, j, l: j) == F(1, 2)
    assert mean(lambda a, j, l: j*(j-1)) == t*u
    assert t*(1-t)*(F(1, 4)+t*u) - t**2*(d-F(1, 2))**2 >= 0
    ha = mean(lambda a, j, l: a)
    hd = mean(lambda a, j, l: j)/r
    hf = mean(lambda a, j, l: l)/f
    ad = mean(lambda a, j, l: a*j)/r
    af = mean(lambda a, j, l: a*l)/f
    dd = mean(lambda a, j, l: j*(j-1))/(r*(r-1))
    df = mean(lambda a, j, l: j*l)/(r*f)
    ff = mean(lambda a, j, l: l*(l-1))/(f*(f-1))
    assert ad*r+af*f == (r-1)*ha
    assert ad+(r-1)*dd+f*df == (r-1)*hd
    assert af+r*df+(f-1)*ff == (r-1)*hf
    assert ha+r*hd+f*hf == r and hd > dd and hf > ff
    scale = 2*(2**b)*den*r*(r-1)*f*(f-1)
    for left, right, z in [(ha, hd, ad), (ha, hf, af), (hd, hd, dd),
                           (hd, hf, df), (hf, hf, ff)]:
        assert max(0, left+right-1) <= z <= min(left, right)
        assert (scale*z).denominator == 1
    assert scale.bit_length() < (3*r)*(comb(3*r, 2)-1)-1
    c = F(1, 100)
    assert ff-c > t and df > t and hf-af == t*(r-d)/f
    assert 0 < (r-d)/f < F(1, 2)
    for j in [0, r]:
        assert positive(1-j*hd-c-t*r*r/(2*s*s), j*df-hf, ff-c)
    count = 0
    for a in [0, 1]:
        for j in sorted({0, 1, 2, s-1, s, s+1, 2*s, r-1, r}):
            for l in [0, 1, 2, 3, 4, f-1, f]:
                val = (1-ha*a-hd*j-hf*l + dd*comb(j, 2)+df*j*l+
                       ff*comb(l, 2)+a*(ad*j+af*l))
                if a and not l:
                    assert val == t*(2*(j-s)**2-1)/den
                assert (val < 0) == (b > 0 and a == 1 and j == s and l == 0)
                assert val >= c*(1-a+comb(l, 2))+t*(F(j*j, 2*s*s)-3)
                count += 1
    return count


def rectangles(n, s, p):
    """Enumerate every nonempty word family and maximal compatible mask side."""
    words = list(map(set, combinations(range(n), s)))
    masks = list(map(set, combinations(range(n), p)))
    tests = 0
    for bits in range(1, 1 << len(words)):
        family = [w for i, w in enumerate(words) if bits >> i & 1]
        scores = [max(len(w & mask) for w in family) for mask in masks]
        assert F(scores.count(s), len(masks)) >= F(len(family), len(words))
        for cap in range(s):
            area = F(len(family)*sum(z <= cap for z in scores),
                     len(words)*len(masks))
            # A rational lower bound for exp(-x) when x < 1 suffices here.
            x = F((s-cap)**2, 4*p)
            assert area <= 1-x
            tests += 1
    return tests


if __name__ == '__main__':
    sizes = (1031, 2053, 4099, 8192, 16381)
    print("Exact loss probes", sum(layer(p, b) for p in sizes
          for b in [0, (p**8-1).bit_length(), 256, 2048]))
    print("Small rectangle tests", rectangles(5, 2, 3)+rectangles(5, 3, 4))
