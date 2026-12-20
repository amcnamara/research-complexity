"""Exact controls for the served-subset criterion and cutoff gap."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod


def flags():
    letters = list(product(range(2), repeat=3))
    checked = 0
    for flip in letters:
        raw = {z: sum((j+1)*(a ^ b) for j, (a, b) in enumerate(zip(z, flip)))
               for z in letters}
        total = sum(raw.values())
        law = {z: F(w, total) for z, w in raw.items() if w}
        for probs in product([F(0), F(1, 3), F(1, 2), F(1)], repeat=3):
            target = {(i, b): p if b else 1-p for i, p in enumerate(probs)
                      for b in range(2)}
            actual = {(i, b): sum(w for z, w in law.items() if z[i] == b)
                      for i, b in target}
            masses = Counter()
            for z, w in law.items():
                keep = [min(1, target[i, b]/actual[i, b]) for i, b in enumerate(z)]
                for pattern in letters:
                    masses[pattern, z] += w*prod(k if d else 1-k for k, d in zip(keep, pattern))
            assert sum(masses.values()) == 1
            for i, b in target:
                selected = 0
                for pattern in letters:
                    if pattern[i]:
                        mass = sum(masses[pattern, z] for z in law if z[i] == b)
                        assert mass <= target[i, b]
                        selected += mass
                        checked += 1
                assert selected == min(actual[i, b], target[i, b])
    return checked


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for x in range(n+1):
        for tail in compositions(n-x, k-1):
            yield (x,) + tail


def projection():
    states = [x for x in product(range(2), repeat=3) if 0 < sum(x) < 3]
    pairs = list(combinations(range(3), 2))
    assert all(len({(x[i], x[j]) for x in states}) == 4 for i, j in pairs)
    count = 0
    for n in range(1, 13):
        for weights in compositions(n, len(states)):
            same = [sum(w for w, x in zip(weights, states) if x[i] == x[j])
                    for i, j in pairs]
            assert sum(same) == n
            assert 3*min(same) <= n
            count += 1
    return count


def cutoff(den, num, n=1000):
    # One selected output is valid at a blank with probability num/den.
    # Multiply (4) by den^(2n) and the fair mask law by 2^n.
    assert n % 20 == 0
    h = 11*n//20
    M = den**h // num**h
    scale = den**(2*n)
    total = 0
    for k in range(n+1):
        single = M * num**k * den**(2*n-k)
        both = M * num**(2*k) * den**(2*n-2*k)
        total += comb(n, k)*min(2*scale, 2*single, scale+both)
    assert total < scale*2**n


if __name__ == "__main__":
    print("flag-pattern tests", flags())
    print("six-state input types", projection())
    cutoff(2, 1)
    cutoff(3, 2)
    print("strict cutoff controls passed at length 1000")
