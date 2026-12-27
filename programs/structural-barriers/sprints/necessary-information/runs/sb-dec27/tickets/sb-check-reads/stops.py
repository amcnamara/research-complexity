"""Exact stopped-edge and anchored-cycle checks. No floating point or packages."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb


def solve(a, left, right, reward):
    """Solve f(j) = reward(j) + (3 f(j+1) + f(j-1))/4 by shooting."""
    def run(first):
        values = {-a: Q(left), 1-a: Q(first)}
        for j in range(1-a, a):
            values[j+1] = (4*(values[j]-reward(j))-values[j-1])/3
        return values

    at0, at1 = run(0)[a], run(1)[a]
    values = run((right-at0)/(at1-at0))
    assert values[a] == right and values[-a] == left
    for j in range(1-a, a):
        assert 4*(values[j]-reward(j)) == 3*values[j+1]+values[j-1]
    return values


@lru_cache(maxsize=None)
def walk(a):
    # Scores run from -a to a, positive for evidence in favor of the truth.
    error = solve(a, 1, 0, lambda j: 0)[0]
    mean = solve(a, 0, 0, lambda j: 1)
    second = solve(a, 0, 0, lambda j: 2*mean[j]-1)
    assert error == Q(1, 3**a+1)
    assert mean[0] == 2*a*(1-2*error)
    assert second[0] >= mean[0]**2
    return error, mean[0], second[0]


def threshold(target, step):
    a = 1
    while 3**(step*a) < target:
        a += 1
    return a


def block(b, eta):
    a = threshold(32*(b+1)**2/eta, 2)
    c = threshold(32/eta, 1)
    p, t, v = walk(a)
    e, u, w = walk(c)
    errors = [Q(0)] * b
    reject = mass = silent = 0
    # Index j receives the running XOR of the first j+1 edges.
    # The last edge returns to the known zero and tests that prediction.
    for mask in range(1 << (b+1)):
        wrong = mask.bit_count()
        probability = p**wrong * (1-p)**(b+1-wrong)
        mass += probability
        prefix, bad = 0, []
        for j in range(b):
            prefix ^= (mask >> j) & 1
            bad.append(prefix)
        if prefix != mask >> b:
            assert wrong % 2 == 1
            reject += probability
        elif wrong:
            assert wrong >= 2 and any(bad)
            silent += probability
            for j, bit in enumerate(bad):
                errors[j] += probability*bit
    assert mass == 1
    assert reject == (1-(1-2*p)**(b+1))/2
    assert reject <= (b+1)*p and e <= eta/32
    assert silent <= comb(b+1, 2)*p*p <= eta/64
    assert max(errors) + reject*e <= eta/16
    expected = (b+1)*t + reject*b*u
    assert expected <= 2*a*(b+1) + (b+1)*Q(1, 3**a)*b*2*c
    # Cauchy-Schwarz with a pre-generated backup walk at every position.
    second_bound = (2*b+1)*((b+1)*v+b*w)
    assert expected**2 <= second_bound
    return 1 << (b+1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for a in range(1, 41):
        walk(a)
    cases = sum(block(b, eta) for b in range(2, 11)
                for eta in (Q(1, 20), Q(1, 1000), Q(1, 10**6), Q(1, 3**30)))
    print("Distinct walk thresholds, block tests, weighted edge patterns",
          walk.cache_info().currsize, 9*4, cases)
