"""Replay with python3.13 -B metrics/information-dec20b/j20-mix-level.py."""
from fractions import Fraction as F
from itertools import product
from math import comb, cos, exp, log, pi, prod, sqrt
import numpy as np


def density(values):
    total = sum(values)
    return [v / total for v in values]


def kl(p, q):
    return sum(float(a) * log(a / b) for a, b in zip(p, q) if a)


def factor(x, z, size):
    # x is a vector of unnormalized masses. Output unnormalized too.
    rows, cols = [F(0)] * size, [F(0)] * size
    for i, a in enumerate(x):
        rows[i & ~z] += a
        cols[i & z] += a
    total = sum(x)
    return [rows[i & ~z] * cols[i & z] / total for i in range(size)]


def check(n):
    size = 4**n
    words = range(size)
    u = [F(1, size)] * size
    level = [sum((x >> (2*j)) & 3 == 3 for j in range(n)) for x in words]
    p = density([F(v == n // 4) for v in level])

    def weight(x, l):
        signs = [2*((x >> j) & 1)-1 for j in range(2*n)]
        energy = sum((1 if (i*5+j*7+l) % 3 else -1)*a*b
                     for i, a in enumerate(signs) for j, b in enumerate(signs[:i]))
        energy += sum(a*(-1)**(i+l) for i, a in enumerate(signs))
        return F(2)**energy

    weights = [F(1, 3), F(2, 3)]
    labels = range(len(weights))
    q = [density([weight(x, l) for x in words]) for l in labels]
    mix = [sum(w*a for w, a in zip(weights, col)) for col in zip(*q)]
    rho = sum(map(min, p, mix))
    count = active = crossed = 0
    info = budget = 0.0
    hit = F(0)
    for l in labels:
        joint = [min(p[x], mix[x])*weights[l]*q[l][x]/mix[x]/rho for x in words]
        b, r = sum(joint), density(joint)
        masks = []
        for z in words:
            paired = [q[l][x]*q[l][x ^ z] for x in words]
            assert factor(paired, z, size) == paired
            count += 1
            retained = [r[x]*r[x ^ z] for x in words]
            mass = sum(retained)
            masks.append(mass)
            if not mass:
                continue
            active += 1
            mu = density(retained)
            nu = factor(mu, z, size)
            assert sum(nu) == 1
            good = [x for x in words if level[x] == level[x ^ z]]
            assert sum(mu[x] for x in good) == 1
            event = sum(nu[x] for x in good)
            crossed += int(event < 1)
            cost = kl(mu, nu)
            assert cost + 1e-11 >= -log(event)
            assert abs(kl(mu, u) - cost - kl(nu, u)) < 1e-10
            info += float(b*mass)*cost
            budget += float(b*mass)*kl(nu, u)
            hit += b*mass*event
        budget += float(b)*kl(masks, u)
    assert (crossed > 0) == (n >= 4)
    assert hit >= rho*rho
    assert info <= -2*log(rho) + 1e-10
    assert budget <= 2*(log(2)+log(n+1)-log(rho))+1e-10
    print(n, count, active, crossed, 'rho, hit, info', float(rho), float(hit), info)


def phase():
    # Separate row and column phases model the effect of frozen exterior bits.
    count = 0
    for r in range(1, 6):
        words = np.array(list(product([0, 1], repeat=r)))
        w = np.array([sqrt(j+1)*(-1)**j for j in range(r)])
        matrix = (words*w) @ (2*words.T-1)
        for t in (0, 1, pi, pi / 3, -pi / 2, 20, 140.2):
            pred = prod(sqrt((1+abs(cos(t*y)))/2) for y in w)
            for a, b in product([-1, 1], repeat=2):
                value = matrix + a*words.sum(1)[:, None]**2 - b*words.sum(1)[None, :]**2
                op = np.linalg.norm(np.exp(1j*t*value)/len(words), 2)
                assert abs(pred - op) < 1e-11
                count += 1
    # Mod 2 leaves a rank-one matrix for every mixed edge.
    assert np.linalg.matrix_rank(np.array([[1, 1], [-1, -1]])) == 1
    print(count, 'tensor tests')


def main():
    for n in [2, 3, 4]:
        check(n)
    for n in range(1, 257):
        a = [comb(n, k)*3**(n-k) for k in range(n+1)]
        assert a[n//4] == max(a) and (n+1)*max(a) >= 4**n
        assert sum(comb(n, k) for k in range((n+3)//4))/2**n <= exp(-n/8)
    print('256 mode and mask bounds')
    phase()


if __name__ == '__main__':
    main()
