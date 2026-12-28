"""Exact finite checks of one-bit equality, the tree test and the table bound."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, isqrt


def below_threshold(z):
    # Compare rational z strictly with (3 + sqrt(2))/14.
    x = 14*z - 3
    return x <= 0 or x*x < 2


def all_rules(n):
    # A fixed tape is a subset of senders and two answer subsets.
    universe = (1 << n)-1
    seen = set()
    for a, b, c in product(range(1 << n), repeat=3):
        hit = (a & b).bit_count()+((a ^ universe) & c).bit_count()
        yes = a.bit_count()*b.bit_count()+(n-a.bit_count())*c.bit_count()
        # (2-sqrt(2))*hit/n - yes/n^2 <= 3/2 - sqrt(2)
        l = 3*n*n - 4*n*hit + 2*yes
        r = 2*n*(n-hit)
        assert l >= 0 and l*l >= 2*r*r
        seen.add((hit, yes-hit))
    # Symmetry makes the two errors constant on their respective orbits.
    return [(1-F(d, n), F(o, n*(n-1))) for d, o in sorted(seen)]


def exact_min(n):
    profiles = all_rules(n)
    best = min(max(a, b) for a, b in profiles)
    for (a, b), (c, d) in combinations_with_replacement(profiles, 2):
        if (a-b)*(c-d) < 0:
            u = (d-c)/(a-b+d-c)
            value = u*a+(1-u)*c
            assert 0 < u < 1 and value == u*b+(1-u)*d
            best = min(best, value)
    assert below_threshold(best)
    print("alphabet, deterministic rules, profiles, optimum", n, 8**n, len(profiles), best)


def two_rules(m):
    # Nearest integer to m*(1-1/sqrt(2)), using integers only.
    k = m - (isqrt(2*m*m)+1)//2
    assert (2*(m-k)-1)**2 < 2*m*m < (2*(m-k)+1)**2
    p = F(k, m)
    assert F(1, 4) <= p <= F(1, 2)
    # Type A accepts iff both lie in the small set.
    # Type B accepts iff both lie in the same half.
    a = F(k*(k-1), m*(m-1))
    b = F(m-2, 2*(m-1))
    w = (1-p-a)/(1-p+b-a)
    assert 0 < w < 1
    value = (1-w)*(1-p)
    assert value == (1-w)*a+w*b
    assert below_threshold(value+F(1, 16*m))
    return k, w


def dyadic(m):
    k, w = two_rules(m)
    # A finite-bit tape even when the two uniform subset laws are not dyadic.
    counts = comb(m, k), comb(m, m//2)
    slots = 1 << (32*m*sum(counts)).bit_length()
    f, g = (1-w)*slots//counts[0], w*slots//counts[1]
    leftovers = slots - f*counts[0] - g*counts[1]
    assert 0 <= leftovers < sum(counts)
    # Charge every leftover slot as a failure on each fixed input.
    # Both positions are distinct in the off-diagonal calculation.
    miss = f*comb(m-1, k) + leftovers
    false = f*comb(m-2, k-2) + 2*g*comb(m-2, m//2-2) + leftovers
    assert below_threshold(F(max(miss, false), slots)+F(1, 32*m))


def paths():
    # Error vectors give a permutation of the 64 paths for each predictor.
    # Test two prefix-dependent predictions and the sharp complementary case.
    choices = [lambda u, j: 0, lambda u, j: 1,
               lambda u, j: u.bit_count() % 2,
               lambda u, j: (u+u//4+j//2) % 2]
    errors = []
    for predict in choices:
        words = []
        for x in range(64):
            u = mistakes = 0
            for j in range(6):
                bit = (x >> j) & 1
                mistakes |= (predict(u, j) ^ bit) << j
                u = 2*u+bit
            words.append(mistakes)
        assert sorted(words) == list(range(64))
        errors.append([e.bit_count() for e in words])
    assert sum(abs(j-3)*comb(6, j) for j in range(7)) == 60
    best = min(sum(map(min, a, b)) for a in errors for b in errors)
    assert best == 132 and F(best, 6*64) == F(11, 32)
    print("six-level minimum average error", F(best, 6*64))


def reports():
    # Sum over every Boolean word for every fixed reconstruction.
    for n in range(1, 11):
        for v in range(1 << n):
            mass = sum(1 << (n - (v ^ y).bit_count()) for y in range(1 << n))
            assert mass == 3**n
    print("table mass identity through ten coordinates")


if __name__ == "__main__":
    for n in range(2, 7):
        exact_min(n)
    for m in range(16, 1025, 2):
        dyadic(m)
    for j in range(10, 513):
        for h in (-2, 0, 2):
            two_rules((1 << j)+h)
    print("dyadic check through 1024, rational mixtures around powers through exponent 512")
    paths()
    reports()
