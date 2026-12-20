"""Finite checks of the sparse forcing, quantile and transfer identities."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, log1p


def bits(n):
    return list(product((0, 1), repeat=n))


def prob(p, b):
    return p if b else 1-p


def forcing():
    levels = 3
    paths = bits(levels)
    nodes = [v for j in range(levels) for v in bits(j)]
    p = {v: F(2+(j % 5), 8) for j, v in enumerate(nodes)}
    # Density factors for a fixed realization of the Laplace signs.
    z = {v: (-1)**(j % 3) for j, v in enumerate(nodes)}
    mass = {}
    tilted = {}
    projected = {}
    step = F(1, 1024)
    for values in bits(len(nodes)):
        r = dict(zip(nodes, values))
        weight = prod(prob(p[v], r[v]) for v in nodes)
        rate = {(): F(1)}
        vdir = {}
        for v in nodes:
            vdir[v] = rate[v]*(r[v]-p[v])
            for b in [0, 1]:
                rate[v+(b,)] = rate[v]*(b == r[v])/prob(p[v], b)
        assert all(1+step*z[v]*vdir[v] > 0 for v in nodes)
        tilt = prod(1+step*z[v]*vdir[v] for v in nodes)
        total = F(0)
        for u in paths:
            vs = [u[:i] for i in range(levels)]
            q = prod(prob(p[v], b) for v, b in zip(vs, u))
            score = sum((2*b-1)*vdir[v]/prob(p[v], b) for v, b in zip(vs, u))
            assert score == rate[u]-1
            total += abs(score)*q
            key = (u, tuple(r[v] for v in vs))
            mass[key] = mass.get(key, 0)+weight
            tilted[key] = tilted.get(key, 0)+weight*tilt
            projected[key] = prod(1+step*z[v]*vdir[v] for v in vs)
        assert total <= 2
    assert all(tilted[k] == mass[k]*projected[k] for k in mass)
    return len(mass)


def prod(values):
    result = 1
    for x in values:
        result *= x
    return result


def variation():
    total = 0
    for x in product([F(1, 4), F(3, 4)], repeat=4):
        for d in product([-1, 0, 1], repeat=4):
            expected = F(0)
            for matches in bits(4):
                a = F(0)
                likelihood = F(1)
                for p, y, hit in zip(x, d, matches):
                    previous = likelihood
                    likelihood *= hit/p
                    a += y*(likelihood-previous)
                expected += abs(a)*prod(prob(p, b) for p, b in zip(x, matches))
            avg = F(0)
            stop = F(0)
            for p, y in zip(x, d):
                stop += (1-p)*abs(avg-y)
                avg = p*avg+(1-p)*y
            assert expected == stop+abs(avg)
            assert sum(abs(y-z) for y, z in zip(d, d[1:])) <= 8*expected
            total += 1
    return total


def quantile(u, b):
    if u < (1-b)/2:
        return log(2*u)-log1p(-b)
    return log1p(b)-log(2*(1-u))


def transport():
    for i in range(1, 2000):
        for b in [-0.1, -0.01, -0.001, 0.001, 0.01, 0.1]:
            u = i/2000
            assert abs(quantile(u, b)-quantile(u, 0)-b) <= 2*b*b
    # Exact unnormalized beta(9,9) integral after x = 1/4 + t/2.
    def moment(j, a, b):
        return sum((-1)**i*comb(b, i)*F(1, a+i+j+1) for i in range(b+1))
    w = moment(0, 8, 8)
    xw = w/4+moment(1, 8, 8)/2
    assert 2*xw == w
    # x^2 w'(x) with w'(x)=16(t^7(1-t)^8-t^8(1-t)^7).
    derivative = sum(c*(moment(j, 7, 8)-moment(j, 8, 7))
                     for j, c in enumerate((1, 4, 4)))
    assert 2*(xw+derivative) == -w
    # Prefix coupling for n fair versus n mildly biased bits.
    for n in (64, 256, 1024):
        delta = 1/n
        loss = 1-(1-delta)**n
        tv = sum(abs(comb(n, j)*(0.5**n)
                     * (1-(1+2*delta)**j*(1-2*delta)**(n-j)))
                 for j in range(n+1))/2
        assert loss > .63 and tv < 2/n**.5
        print(n, "prefix mismatch", round(loss, 6), "true TV", round(tv, 6))


if __name__ == "__main__":
    print("off-path cancellations", forcing(), "variation checks", variation())
    transport()
    print("11994 Laplace quantiles and exact weighted drift pass")
