"""Exact controls for auxiliary independent proposals and rare outcomes."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def check(base, alt, length):
    size = len(base)
    output = [Q(0)]*size
    misses = 0
    checks = 0
    for pool in product(range(size), repeat=length):
        mass = prod(base[i] for i in pool)
        norm = sum((alt[i]/base[i]-1)**2 for i in pool)/length
        residual = mass
        for i in pool:
            accept = alt[i]/(2*base[i])
            assert 0 <= accept <= 1
            output[i] += residual*accept
            residual *= 1-accept
            assert ((alt[i]/base[i]-1)/(alt[i]/base[i]))**2 <= 4*length*norm
            checks += 1
        misses += residual
    assert misses == Q(1, 2**length)
    for x, y in zip(output, alt):
        assert x+misses*y == y
    return checks


def latent():
    # One initial proposal, then exact fallback if rejected. The latent
    # user's type has equal priors and replies with probabilities .4 and .6.
    p = [Q(2, 5), Q(3, 5)]
    proposal = Q(2, 5)
    actual = p[1]/sum(p)
    # Conditioning on proposal=one and final output=one.
    weights = [u/(2*proposal)+(1-u/(2*proposal))*u for u in p]
    changed = weights[1]/sum(weights)
    assert changed != actual
    return actual, changed


if __name__ == "__main__":
    total = 0
    for k in [2, 5, 10, 20, 50]:
        eps = Q(1, 2**k)
        base = [eps, eps, 1-2*eps]
        alt = [eps*Q(6, 5), eps*Q(4, 5), 1-2*eps]
        for l in range(1, 6):
            total += check(base, alt, l)
        # Evaluation on a rare outcome costs at least this squared norm ratio.
        assert (alt[0]/base[0]-1)**2 == sum(
            y*(x/y-1)**2 for x, y in zip(alt, base))/(2*eps)
    print("proposal coordinates", total)
    print("actual and incorrectly augmented posterior", latent())
