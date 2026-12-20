"""Finite flag enlargement, sign-dependent lifts and private parity repair."""
from fractions import Fraction as F
from itertools import product
from math import prod

sign = (-1, 1)
alphabet = (-1, 0, 1)


def row(x, y):
    return F(1, 2) if not y else F(5+3*x*y, 20)


def enlargement():
    # Eight independent-flag outcomes, each with an arbitrary success
    # probability in {0,1/2,1}. Use integer masses with denominator 64.
    weight = tuple(3**(3-i.bit_count()) for i in range(8))
    assert sum(weight) == 64
    n = 0
    for f in product(range(3), repeat=8):
        mean = sum(a*b for a, b in zip(weight, f))
        if not mean:
            continue
        good = [i for i in range(8) if 128*f[i] >= mean]
        mass = sum(weight[i] for i in good)
        assert 4*mass >= mean
        dist = [min((i^j).bit_count() for j in good) for i in range(8)]
        # Hamming distance changes by at most one when a flag is resampled.
        for i in range(8):
            for bit in (1, 2, 4):
                assert abs(dist[i]-dist[i^bit]) <= 1
        n += 1
    return n


def lifts():
    rho, sd = F(3, 5), F(4, 5)
    for pair in product(range(-3, 4), repeat=2):
        theta = dict(zip(sign, [a/sd for a in pair]))
        b = -sd**2 * sum(theta.values()) / rho

        def u(x, y):
            return 2*theta[x]*(y-rho*x)+x*b if y else -x*b

        for x in sign:
            assert sum(row(x, y)*u(x, y) for y in alphabet) == 0
            for w in sign:
                assert (u(x, w)+u(x, 0))/2 == theta[x]*(w-rho*x)
        for y in alphabet:
            assert sum(row(x, y)*u(x, y) for x in sign) == 0
    return 49


def repair():
    cases = 0
    # The panel identity and its coefficient use the whole input.
    for x in product(sign, repeat=4):
        panel = sum(a == 1 for a in x) % 4
        pivot = (panel+1) % 4
        mass = 0
        for z in product(alphabet, repeat=4):
            obs = prod(row(a, b) for a, b in zip(x, z))
            parity = (-1)**z.count(0)
            g = F(prod(x), 2)*(z[panel] if z[panel] else F(3, 5)*x[panel])
            direct = obs*(1+parity*g)
            via_message = 0
            for choice in sign:
                status = choice * (-1)**(z.count(0)-int(not z[pivot]))
                if status != (1 if z[pivot] else -1):
                    continue
                sent = row(x[panel], z[panel])*(1+choice*g)/2
                copied = prod(row(x[i], z[i]) for i in range(4) if i not in (panel, pivot))
                via_message += sent*copied*2*row(x[pivot], z[pivot])
            assert direct == via_message
            mass += via_message
            cases += 1
        assert mass == 1
    return cases


if __name__ == "__main__":
    print("flag tests", enlargement(), "lifts", lifts(), "private cells", repair())
