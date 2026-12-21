"""Finite path, schedule and packing checks for the one-bit log spectrum."""
from fractions import Fraction as F
from math import ceil, comb, log, exp, isqrt, sin


def paths(d, v, i, direction=0, paid=0):
    # Four times scaled mean is v. Allow all errors in [-1,1] in grid units.
    if i == 0 or (4*i <= v+4 and i <= d):
        cost = paid + int(i > 0)
        if direction < 0 or i == d:
            yield i, cost
        else:
            yield from paths(d, v, i+1, 1, cost)
    if i == d+1 or (4*i >= v-4 and i > 0):
        cost = paid + int(i <= d)
        if direction > 0:
            yield i-1, cost
        else:
            yield from paths(d, v, i-1, -1, cost)


def scans():
    count = 0
    for d in range(1, 31):
        for v in range(4*d+1):
            for prev in range(d+1):
                seen = False
                for i, paid in paths(d, v, prev):
                    seen = True
                    assert abs(4*i-v) <= 8
                    assert paid <= abs(prev-i)+2
                    count += 1
                assert seen
    return count


def schedules():
    checks = 0
    for r in [F(401, 400), F(3, 2), F(2)]:
        a = r/(r-1)
        b = 2*a/(r-1)
        c = (a+b)/(r-1)
        f = lambda k: a*k*k+b*k+c
        for k in range(1, 201):
            assert f(k)-f(k+1)/r == k*k
            checks += 1
    ratio = exp(1/400)
    for j in [10**a for a in range(1, 61)]:
        h = min(j, ceil(log(j)/log(ratio)))
        if h < j:
            assert exp(-h*log(ratio)) <= (1+1.e-11)/j
        assert h*(h+1)*(2*h+1)//6 <= 10**11*j
        checks += 1
    # Highly oscillatory geometric sweeps, including exact zeros.
    for x0 in [1.e-8, .001, .5, 1, 10, 1000]:
        values = [(sin(x)/x)**2 for x in (x0*ratio**j for j in range(15001))]
        assert sum(abs(x-y) for x, y in zip(values, values[1:])) < 4
        checks += 1
    return checks


def packing():
    tests = 0
    for bits in range(16, 513):
        n = 2**bits+7
        m = bits//8
        base = isqrt(n)+1
        assert sum(base << (2*j+1) for j in range(m)) <= n
        assert (m*base)**2 >= n
        volume = sum(comb(m, j) for j in range(m//4+1))
        assert volume**4 * 3**(4*m) <= 3**m * 4**(4*m)
        tests += 1
    for x in range(128):
        for y in range(128):
            def positions(a):
                return [2*i+((a >> i) & 1) for i in range(7)]
            # Cost in log(2)/7 units by integrated CDF difference.
            total = sum(abs(sum(t <= j for t in positions(x)) -
                            sum(t <= j for t in positions(y))) for j in range(14))
            assert total == (x ^ y).bit_count()
            tests += 1
    return tests


if __name__ == "__main__":
    print("scan paths", scans())
    print("schedule and variation controls", schedules())
    print("packing checks", packing())
