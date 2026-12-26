"""Finite checks of the two marginal laws, moving a flag and raising blanks."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, perm


def constant_count(c, distinct):
    assert len(c) == distinct and len(set(c.values())) == 1


def clipped_product():
    # Choose all n trials with bias 1/3. The last one is deleted for the
    # product mask on remaining zeros conditional on the high live slot.
    cases = 0
    for n in range(1, 7):
        low, high = Counter(), Counter()
        for order in permutations(range(n)):
            for bits in product((0, 1), repeat=n):
                hits = sum(bits)
                count = sum(bits[:-1])
                assert max(hits - 1, 0) <= count
                low[tuple(sorted(order[:hits]))] += 2**(n-hits)
                high[order[0], tuple(sorted(order[1:count+1]))] += 2**(n-hits)
                cases += 1
        assert len(low) == 2**n and len(high) == n*2**(n-1)
        for hit, mass in low.items():
            assert mass == 2**(n-len(hit))*factorial(n)
        for (live, hit), mass in high.items():
            assert live not in hit
            assert mass == 3*2**(n-1-len(hit))*factorial(n-1)
    return cases


def replacement():
    cases = 0
    for n in range(1, 7):
        for guesses in range(2**n-1):
            usable = n-guesses.bit_count()
            for h in range(1, n+1):
                first = Counter()
                for order in permutations(range(n)):
                    prefix = sum(1 << j for j in order[:h])
                    if prefix & ~guesses == 0:
                        continue
                    u = 1 << order[0]
                    w = next(1 << j for j in order if not guesses & (1 << j))
                    first[w] += 1
                    for z in (0, 1):
                        frozen = (u*z) & ~guesses
                        final = w*z
                        assert frozen & ~final == 0
                        assert final & guesses == 0
                        assert (final & ~frozen) & ~prefix == 0
                        cases += 1
                constant_count(first, usable)
                miss = comb(n-usable, h)
                assert sum(first.values())*comb(n, h) == factorial(n)*(comb(n, h)-miss)
    return cases


def refills():
    cases = 0
    for n in range(1, 7):
        for guesses in range(2**n):
            avail = [j for j in range(n) if not guesses & (1 << j)]
            for d in range(len(avail)+1):
                prefixes = Counter(order[:d] for order in permutations(avail))
                constant_count(prefixes, perm(len(avail), d))
                p = Fraction(len(prefixes), perm(n, d))
                assert p >= 1 - Fraction(d*guesses.bit_count(), n)
                cases += sum(prefixes.values())
    return cases


def physical():
    cases = 0
    for d in range(1, 4):
        full = (1 << (2*d))-1
        genuine = Counter()
        for order in permutations(range(2*d)):
            base = sum(1 << i for i in order[:d])
            live = 1 << order[d]
            higher = base | live
            genuine[base, higher] += 1
            for old, new, erased in product((0, 1), repeat=3):
                if old > new or new > old + erased:
                    continue
                pos = base | (old*live)
                neg = full & ~(pos | (erased*live))
                target = base | (new*live)
                assert pos & ~target == neg & target == 0
                cases += 1
        constant_count(genuine, comb(2*d, d)*d)
    return cases


if __name__ == "__main__":
    print("trials, replacements, refills, lifts",
          clipped_product(), replacement(), refills(), physical())
