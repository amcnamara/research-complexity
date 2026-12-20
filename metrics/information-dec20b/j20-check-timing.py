"""Exact before-selection projection test with private Alice and Bob coins.

For each tested bit map Alice privately randomizes its reply. Bob sends
a fair first bit and keeps an independent private bit used only in the
report. Either report bit can be selected with probability 1/2 at
every input. The complementary selections have empty intersection.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


def prob(p, bit):
    return p if bit else 1-p


def controls(priors, noise, alice, bob):
    n = len(priors)
    words = list(product(range(2), repeat=n))
    current = [noise+(1-2*noise)*p for p in priors]
    theta = (1-2*noise)**2
    flip = alice*(1-bob)+bob*(1-alice)
    assert flip == sum(prob(alice, a)*prob(bob, b)
                       for a, b in product(range(2), repeat=2) if a != b)
    px = [prod(prob(p, bit) for p, bit in zip(current, x)) for x in words]
    # Law of X conditional on all latent bits except the query.
    groups = []
    for i in range(n):
        for v in words:
            if v[i]:
                continue
            wt = prod(prob(p, v[j]) for j, p in enumerate(priors) if j != i)
            if not wt:
                continue
            rows = []
            for b in range(2):
                row = [int(x[i] == b)*prod(prob(noise, x[j] ^ v[j])
                                           for j in range(n) if j != i)
                       for x in words]
                assert sum(row) == 1
                rows.append(row)
            groups.append((current[i], wt, rows))
    tight = 0
    for table in product(range(2), repeat=len(words)):
        # Conditional on B=0. For B=1 replace h by 1-h, giving the same
        # energy and mean absolute difference. Swapping flags also does so.
        h = [prob(flip, t) for t in table]
        assert all((u+(1-u))/2 == F(1, 2) for u in h)
        mean = sum(p*u for p, u in zip(px, h))
        var = sum(p*(u-mean)**2 for p, u in zip(px, h))
        energy, absolute = F(0), F(0)
        for p, wt, rows in groups:
            diff = sum((a-b)*u for a, b, u in zip(*rows, h))
            energy += wt*p*(1-p)*diff**2
            absolute += 2*wt*p*(1-p)*abs(diff)
        assert (1-theta)*energy <= var
        tv = absolute/n
        assert 4*n*(1-theta)*tv**2 <= 1
        if table == tuple(sum(x) % 2 for x in words) and all(p == F(1, 2) for p in priors):
            assert tv == abs(1-2*flip)*abs(1-2*noise)**(n-1)/2
            assert energy == n*theta**(n-1)*var
            tight += 1
    return 2**len(words), tight


if __name__ == "__main__":
    fair = [F(1, 2)]*3
    cases = [(fair, F(0), F(0), F(0)),
             (fair, F(1, 4), F(0), F(0)),
             (fair, F(1, 3), F(1, 4), F(1, 5)),
             ([F(0), F(1, 7), F(1)], F(1, 11), F(1, 4), F(1, 5)),
             ([F(1, 2**80), F(7, 8), F(9, 10)], F(1, 128), F(1, 8), F(1, 4))]
    results = [controls(*c) for c in cases]
    print(sum(r[0] for r in results), "private-coin maps,",
          sum(r[1] for r in results), "exact parity projection identities")
