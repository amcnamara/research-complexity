"""Frequency partition, window identities and adverse packet controls."""
from fractions import Fraction
from math import comb, pi, sin


def dist(x, m):
    return min(x % m, (-x) % m)


def hat(x, b, n):
    return max(0, b-dist(x, n))/b  # exact dyadic


def low(x, b, n):
    return 2*hat(x, 2*b, n)-hat(x, b, n)


def frequencies():
    checks = 0
    for n in (256, 512, 1024, 2048, 4096):
        b = 32
        while b <= n//4:
            step = b//8
            def delta(x):
                nxt = 1 if b == n//4 else low(x, 2*b, n)
                return nxt-low(x, b, n)
            nodes = [(x, delta(x)) for x in range(0, n, step) if delta(x)]
            assert len(nodes) <= 64
            for c, _ in nodes:
                assert dist(c, n) >= b
                assert dist(c, n)-3*(step+b//24) >= b/2
            for x in range(n):
                assert sum(v*hat(x-c, step, n) for c, v in nodes) == delta(x)
                checks += 1
            b *= 2
    # A broad packet containing multiples of 3 and 6 has a zero triple.
    assert dist(3+3-6, 256) == 0
    return checks


def kernels():
    checks = 0
    for n in [512, 1024, 2048]:
        for b in [8, 16, 32, 64]:
            def window(x):
                if x % n == 0:
                    return 1.
                return (sin(pi*b*x/n)/(b*sin(pi*x/n)))**2
            kernel = [b*window(x)/n for x in range(n)]
            assert abs(sum(kernel)-1) < 1e-11
            for x in range(n):
                assert abs(sum(window(x-j*n//b) for j in range(b))-1) < 1e-11
            for h in [1, 2, 3, 5, 10, 127]:
                variation = sum(abs(y-kernel[(x+h) % n]) for x, y in enumerate(kernel))
                assert variation <= 4*pi*b*h/n
            checks += n
    return checks


def packets():
    checks = 0
    for m in [31, 67, 129]:
        for a in (m//4, m//2, 3*m//4):
            # Rational center law on the balanced cycle with n=3m.
            u = [comb(m, j)**3*a**(3*j)*(m-a)**(3*(m-j)) for j in range(m+1)]
            assert u.index(max(u)) == a
            d = sum(u)
            for h in range(2, 10):
                masses = [Fraction(sum(u[j:j+h]), d) for j in range(0, m+1, h)]
                for v in ([1]+[0]*(h-1), list(range(1, h+1)), [1]*h):
                    t = [Fraction(a, sum(v)) for a in v]
                    loss = sum(abs(x-Fraction(1, h)) for x in t)
                    for rival in (masses, masses[::-1], [Fraction(1, len(masses))]*len(masses)):
                        cost = sum(abs(p*x-q/h) for p, q in zip(masses, rival) for x in t)
                        assert cost >= loss
                        if rival == masses:
                            assert cost == loss
                        checks += 1
    return checks


if __name__ == "__main__":
    print("dyadic frequencies", frequencies())
    print("window sum checks", kernels())
    print("exact packet comparisons", packets())
