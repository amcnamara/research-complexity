"""Exact check with two phases having different predictive dimensions."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

bits = (0, 1)
bias = F(1, 5)


def bern(x, b):
    return b if x else 1-b


def trial(rates):
    # Hidden bits repeat twice. The observer sees independent noisy letters.
    def obs(x, y):
        return bern(y, rates[x])

    def marginal(y):
        return sum(bern(x, bias)*obs(x, y) for x in bits)

    def pair(y, z):
        return sum(bern(x, bias)*obs(x, y)*obs(x, z) for x in bits)

    def expected(word, phase):
        if not word:
            return F(1)
        if phase or len(word) == 1:
            return marginal(word[0])*expected(word[1:], 0)
        return pair(*word[:2])*expected(word[2:], 0)

    # Dimension zero uses one point. Dimension one uses two interior
    # posterior endpoints indexed by the noisy half-pair just observed.
    post = tuple(bias*obs(1, y)/marginal(y) for y in bits)
    assert 0 < min(post) < bias < max(post) < 1
    assert sum(marginal(y)*post[y] for y in bits) == bias
    dist = {(None, None): F(1, 2)} | {(z, None): marginal(z)/2 for z in bits}

    def step(mu, seen=None):
        new = defaultdict(F)
        for (state, pending), mass in mu.items():
            if pending is not None:
                if seen in (None, pending):
                    new[state, None] += mass
                continue
            for y, z in product(bits, repeat=2):
                if seen not in (None, y):
                    continue
                if state is None:
                    new[None, z] += mass*pair(y, z)
                else:
                    half = sum(bern(x, post[state])*obs(x, y) for x in bits)
                    new[z, z] += mass*half*marginal(z)
        return new

    after = step(dist)
    assert after != dist and step(after) == dist
    stationary = {k: v/2 for k, v in (dist | after).items()}
    assert len(stationary) == 7 and step(stationary) == stationary
    count = 0
    frontier = {(): stationary}
    for _ in range(10):
        frontier = {w+(b,): step(mu, b) for w, mu in frontier.items() for b in bits}
        for w, mu in frontier.items():
            assert sum(mu.values()) == (expected(w, 0)+expected(w, 1))/2
            count += 1
    return count


if __name__ == "__main__":
    print(sum(trial(w) for w in [(F(3, 4), F(1, 7)), (F(1, 2**30), F(2, 3)),
                                 (F(1, 3), F(1, 3)+F(1, 2**30))]),
          "exact stationary words with changing phase rank")
