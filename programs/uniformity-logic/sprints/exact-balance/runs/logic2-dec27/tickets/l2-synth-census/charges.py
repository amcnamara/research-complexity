"""Dyadic charges, exact deadlines and a miniature four-increment walk."""
from collections import Counter
from fractions import Fraction as Q
from math import comb


def ceiling_power(x):
    return 1 << (x-1).bit_length()


def limit(r, b):
    # zeta = 1/b. Determine the exponent before forming the power.
    x = (r+1)**(b+1)
    d = 1 << ((x.bit_length()-1)//b)
    assert d**b <= x < (2*d)**b
    return d


def scale():
    eligible, passed = [], []
    schedules = 0
    for n in range(1,2049):
        N = 1 << n
        K = 1 << ((n+9)//10)
        T = 2304*n*K*K
        assert T % (12*K) == 0
        assert T == 16*n*(12*K)**2
        B = ceiling_power(16*T)
        if B*B > 2*N:
            continue
        M = 2*N//B
        H = M//B
        assert H*B*B == 2*N
        assert 2*N+4*(T-1)*(2*M+H.bit_length()-1) <= 4*N
        eligible.append(n)
        assert 48*N <= N**4
        if 48*N*T*(T+1)*(B-1)**4 > H**4:
            continue
        passed.append(n)
        # The first line below tests code space including both roundings.
        assert 128*(K*n)**2 <= 2*N
        # Primitive witness volume, not a bound on the interpreter constant.
        assert K*T*limit(2*N-1,10) < limit(4*N,2)
        for t in (1, K//2, K):
            m = 8*K-4*t+3
            assert 4*K+1 <= m-2 < m <= 8*K-1
            assert (m-2)*T//(12*K) == m*T//(12*K)-2*T//(12*K)
            schedules += 1
    print("seed fits, union bound fits, marker schedules", len(eligible),len(passed),schedules)
    print("first fits and start of tested final run",eligible[0], passed[0],
          1+max(set(eligible)-set(passed)))


def convolve(a, b):
    c = Counter()
    for i,x in a.items():
        for j,y in b.items():
            c[i^j] += x*y
    return c


def walk():
    # Eight bits, two four-bit windows, uniform stride in {0,1}.
    # Each transition below uses four independent sources and strides.
    inc = Counter((y & 15) | (((y >> b) & 15) << 4) for y in range(256)
                  for b in range(2))
    pair = convolve(inc,inc)
    step = convolve(pair,pair)
    def signmean(mask, law):
        return Q(sum(v*(-1)**((mask & x).bit_count()) for x,v in law.items()),
                 sum(law.values()))
    for mask in range(1,256):
        a = signmean(mask,inc)
        assert signmean(mask,step) == a**4 <= Q(1,16)
    assert signmean(17,step) == Q(1,16)
    # Using the same draw four times makes every increment zero.
    assert signmean(17,Counter(x^x^x^x for x in inc)) == 1
    checks = 0
    for width in range(4,9):
        def vote(x):
            y = x & ((1 << width)-1)
            return int(y.bit_count() % 3 == 1) if width != 6 else (y & 17).bit_count() % 2
        p = Q(sum(map(vote,range(256))),256)
        dist = Counter((x,vote(x)) for x in range(256))
        hits = list(map(vote,range(256)))
        for t in range(1,6):
            before, joint, nxt = Counter(), Counter(), Counter()
            for (x,k), mass in dist.items():
                before[k] += mass
                for z,freq in step.items():
                    y = x^z
                    w = mass*freq
                    nxt[y,k+hits[y]] += w
                    if hits[y]:
                        joint[k] += w
            for k in range(t+1):
                prob = Q(before[k],sum(dist.values()))
                assert abs(Q(joint[k],sum(nxt.values()))-p*prob) <= Q(1,16)
                independent = comb(t,k)*p**k*(1-p)**(t-k)
                assert abs(independent-prob) <= Q(2*t,16)
                checks += 1
            dist = nxt
    print("nonconstant parities, joint and point checks",255,checks)


if __name__ == "__main__":
    for r in range(65536):
        for b in (2,10):
            limit(r,b)
    print("exact dyadic deadlines",2*65536)
    scale()
    walk()
