"""Diagnostics for path-only access to the two candidate families."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def miniature():
    # Two active originals, with x=0,1. Repeat once on each original
    # after the first W digit. Include both original terminal labels.
    variation = collisions = 0
    for u, v in product(range(4), repeat=2):
        for i, j in product(range(2), repeat=2):
            w = (u, (u & 2) + i, v, (v & 2) + j)
            collide = bool(set(w[:2]) & set(w[2:]))
            collisions += collide
            laws = [Counter(), Counter()]
            for h in product(range(2), repeat=4):
                for s in [0, 1]:
                    ideal = [h[z] ^ (s*(a//2)) for a, z in enumerate(w)]
                    for noise in product([0, 1], repeat=4):
                        record = tuple(y ^ e for y, e in zip(ideal, noise))
                        laws[s][record] += 9**(4-sum(noise))
            if not collide:
                assert laws[0] == laws[1]
            variation += sum(abs(c-laws[1][z]) for z, c in laws[0].items())
    tv = F(variation, 2*64*16*10**4)
    assert 0 < tv < F(collisions, 64)
    print("miniature TV", tv, "collision", F(collisions, 64))


def capped():
    cases = 0
    for p, a, q in product([F(x, 8) for x in range(9)], repeat=3):
        score = min(a, q)/a if a else F(0)
        assert abs(p*score-min(p, q)) <= abs(p-a)
        cases += 1
    # One observed word from a Bernoulli law. Fresh empirical mass
    # from K observations, with zero mass reported on an unseen symbol.
    p, q, K = F(1, 10), F(1, 2), 5
    score = err = missed = F(0)
    for i in range(K+1):
        mass = comb(K, i)*p**i*(1-p)**(K-i)
        for x, y, z in [(p, F(i, K), q), (1-p, 1-F(i, K), 1-q)]:
            score += mass*x*(min(y, z)/y if y else 0)
            err += mass*abs(x-y)
            missed += mass*x*(y == 0)
    assert abs(score - (1-abs(p-q))) <= err and missed > 0
    print("score cases", cases, "expected score", score, "missed", missed)


def collide(left, right):
    index = {v: i for i, v in enumerate(left)}
    for j, v in enumerate(right):
        if v in index:
            return index[v], j
    return None


def stages():
    # Keep only active original heads and repeated tails. All selected
    # observations have the true independent terminal noise.
    rng = Random(20261220)
    n = 20
    L = 1 << (n//2)
    T = 8*(1 << (n//4))
    m = 8*T*n*n
    good = 0
    trials = 500
    for _ in range(trials):
        s = rng.randrange(2)
        # Skip inactive originals via an exact sample of active positions
        # using binomialvariate from Python's Random implementation.
        active = rng.binomialvariate(m, 1/n**2)
        zero = rng.binomialvariate(active, .5)
        if min(zero, active-zero) < T:
            continue
        for _ in range(2):
            a = [rng.randrange(L) for _ in range(T)]
            b = [rng.randrange(L) for _ in range(T)]
            hit = collide(a, b)
            if hit is None:
                break
            i, j = hit
            assert a[i] == b[j]
        else:
            bit = rng.randrange(2)
            y0 = bit ^ (rng.randrange(10) == 0)
            y1 = bit ^ s ^ (rng.randrange(10) == 0)
            good += (y0 ^ y1) == s
    assert 3*good > 2*trials
    print("two stages", good, "/", trials)


if __name__ == "__main__":
    miniature()
    capped()
    stages()
