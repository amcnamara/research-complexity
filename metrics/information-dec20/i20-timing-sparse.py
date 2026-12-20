"""Checks for sparse reverse rates and requested atoms."""
from math import comb, log2, sqrt
from fractions import Fraction as Q
from itertools import product


def mode():
    cases = 0
    for n in range(2, 241):
        for size in range(1, n):
            mass = comb(n, size)*size**size*(n-size)**(n-size)
            assert (4*size+2)*mass >= n**n
            cases += 1
    return cases


def div(p, q):
    if p == 0:
        return -log2(1-q)
    if p == 1:
        return -log2(q)
    return p*log2(p/q)+(1-p)*log2((1-p)/(1-q))


def finite_density():
    cases = 0
    for rn in range(1, 50):
        r = rn/50
        for a in range(1, 21):
            t = a/20
            for b in range(1, 20):
                d = b/20
                m = r*t+(1-r)*d
                price = div(t, m)+(1-r)/r*div(d, m)
                assert div(t, m) <= price+1e-12
                assert abs(price+div(m, d)/r-div(t, d)) < 1e-10
                cases += 1
    for bits in (1/256, 1/32, .5, 1, 2, 5, 10):
        power = 2**(-2*bits)
        f = power/(2*(1+sqrt(1-power)))
        assert abs(div(.5, f)-bits) < 1e-12
        assert 0 < f < .5 * 2**(-bits)
    return cases


def likelihood():
    # On three queried sites among ten, compare to the reference law.
    # Target shows each queried bit with probability 1/2. Off request,
    # proposal and target use the same probability 1/8.
    # Compute exact event weights with common denominator 8^10.
    grouped = {}
    for y in product((0, 1), repeat=10):
        a, b = sum(y[:3]), sum(y[3:])
        target = 4**3 * 7**(7-b)
        proposal = 7**(10-a-b)
        assert Q(target, proposal) == Q(4**3, 7**(3-a))
        grouped[y[:3]] = grouped.get(y[:3], 0)+target
    assert set(grouped.values()) == {8**10//8}
    return 2**10


def rare_atom():
    # Requested mass 1/k on a flag of ordinary mass 2^(-k).
    # The flag probability vanishes but the divergence charge tends to one.
    for k in (8, 16, 32, 64, 128, 256, 512):
        p, q = 1/k, 2.0**(-k)
        assert 1-(log2(k)+2)/k <= div(p, q) <= 1
    return 7


if __name__ == '__main__':
    print("Mode, density, likelihood, rare:", mode(), finite_density(), likelihood(), rare_atom())
