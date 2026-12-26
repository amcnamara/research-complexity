"""Exact prefix, addressing, clip and pairing checks plus continuous grid diagnostics."""
from fractions import Fraction as F
from math import ceil, exp, expm1, isqrt, ldexp, lgamma, log, log1p, sqrt


def select(bits, x, choose):
    """First qualifying index via the complement integer."""
    top = 2**bits - 1
    return any((top - x >= top - t) and choose(t) for t in range(top + 1))


def checks_of_prefixes():
    cases = 0
    for a in range(1, 8):
        k = 2**a
        for t in range(k):
            z = 0
            for i in range(a):
                d = 2**(a-i-1)
                for x in range(2**i):  # includes prefixes unreachable at this t
                    def at(j):
                        return (2*j + 1)*d <= t
                    assert select(i, x, at) == at(x)
                    cases += 1
                z = 2*z + int(at(z))
            assert z == t
            for fresh in range(k):
                def bit(j):
                    return min(j+1, k-1) <= fresh
                assert select(a, z, bit) == bit(z)
                cases += 1
    return cases


def probability(k, d):
    # d = k*(density - j/k). At large k use the limiting evaluation
    # of log1p(-y)/y at zero once the correction is subnormal.
    mean = exp(k*log1p(d/k))
    y = ldexp(mean, -k)
    return -expm1(-mean if y < 1e-300 else mean * log1p(-y) / y)


def grid():
    windows = points = 0
    for q in (2048, 3071, 4096, 8192, 12345, 32768, 65535):
        k = 2**(q.bit_length()-1)
        u = q-(k.bit_length()-1)
        a = isqrt(u-1) + 1
        assert probability(k, -.2) < .58 and .68 < probability(k, .2)
        for i in range(-200, 201):
            d = i/1000
            assert probability(k, d+1)-probability(k, d) > .20
            points += 1
        for j in range(u//(40*a)):
            c = F(58, 100) + F(4*a*j, u)
            assert c + F(4*a, u) <= F(68, 100)

            def inv(p):
                lo, hi = -.2, .2
                for _ in range(52):
                    mid = (lo+hi)/2
                    if probability(k, mid) < p:
                        lo = mid
                    else:
                        hi = mid
                return lo
            width = inv(float(c + F(3*a, u))) - inv(float(c + F(a, u)))
            assert 4 < width * sqrt(u) < 7
            left = c*u
            for bias in range(9):
                p = float(c + F((4+bias)*a, 4*u))
                chance = 0.
                for count in range(ceil(left), ceil(left+4*a)):
                    log_mass = (lgamma(u+1)-lgamma(count+1)-lgamma(u-count+1)
                                + count*log(p)+(u-count)*log1p(-p))
                    chance += exp(log_mass)
                gap = probability(k, inv(p)+1) - p
                assert .75 < chance < 1.00001 and gap * chance > .15
            windows += 1
    return windows, points


def hidden():
    clips = pairs = 0
    for length in range(1, 41):
        for d in range(1, 9):
            for w in range(-1, length+1):
                for z in [F(0), F(1, 5), F(1)]:
                    yes = no = 0
                    for lo in range(0, length, d):
                        hi = min(length, lo+d)
                        yes += int(w >= lo)
                        no += 1 if w >= hi else z if w >= lo else 0
                    assert yes-no == (1-z)*int(0 <= w < length)
                    clips += 1
    for a in [F(1, 9), F(3, 4), F(1)]:
        for b in [F(1, 8), F(5, 9), F(1)]:
            for i in range(13):
                z = F(i, 12)
                for j in range(-20, 21):
                    sign = z*F(j, 20)
                    for t in range(1, 8):
                        h = (1-z)/t
                        baseline1 = (1-a)/2
                        baseline2 = 1-b
                        forward = max(0, (baseline1+a*(h+sign)/2)-baseline1)
                        reverse = max(0, (baseline2+b*(h-sign)/2)-baseline2)
                        assert forward+reverse >= min(a, b)*(h+abs(sign))/2
                        pairs += 1
    return clips, pairs


if __name__ == "__main__":
    print("frozen choices:", checks_of_prefixes())
    print("windows, bucket samples:", *grid())
    print("clips, two-phase mixtures:", *hidden())
