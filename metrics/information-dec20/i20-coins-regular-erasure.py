"""Exact support ranks, exponential moments and the star obstruction."""
from collections import Counter
from fractions import Fraction as F


def qu_indices():
    words = range(16)
    count = passed = 0
    profiles = set()
    for a in range(1, 1 << 16):
        family = [x for x in words if a >> x & 1]
        if len(family) & (len(family)-1):
            continue
        rank = []
        for s in words:
            multiplicities = Counter(x & ~s for x in family)
            sizes = set(multiplicities.values())
            if len(sizes) != 1:
                break
            rank.append(sizes.pop().bit_length()-1)
        else:
            count += 1
            profiles.add(tuple(rank))
            for x in family:
                for s in words:
                    fiber = [y for y in family if not (y^x) & ~s]
                    r = 0
                    for y in fiber:
                        r |= x^y
                    assert rank[r] == rank[s]
                    passed += 1
    for g in profiles:
        for s in words:
            for t in words:
                assert g[s | t]+g[s & t] >= g[s]+g[t]
            for i in range(4):
                assert 0 <= g[s | 1 << i]-g[s] <= 1
    return profiles, count, passed


def mgf(profiles):
    tests = 0
    for g in profiles:
        for q, p in [(F(1, 2), F(1, 4)), (F(2, 3), F(1, 2)), (F(3, 4), F(1, 5))]:
            base = q*(1-p)/(p*(1-q))
            lhs = sum(p**s.bit_count()*(1-p)**(4-s.bit_count())*base**v
                      for s, v in enumerate(g))
            e = sum(q**s.bit_count()*(1-q)**(4-s.bit_count())*v
                    for s, v in enumerate(g))/q
            assert lhs**e.denominator <= ((1-p)/(1-q))**e.numerator
            tests += 1
    return tests


def star():
    q, p = F(9, 10), F(3, 5)
    words = range(16)

    def weight(u, s):
        return u**s.bit_count() * (1-u)**(4-s.bit_count())

    def required(s):
        return s if s & 8 and s & 7 else 0

    def factor(s):
        return {4: F(81, 16), 3: F(27, 32)}.get(required(s).bit_count(), F(313, 1528))

    # Preserve the q masses on upper stars and use spare empty-requirement
    # mass to increase the probability of every two-point star.
    out = {s: weight(p, s)*factor(s) for s in words}
    assert sum(out.values()) == 1
    for s in words:
        if required(s):
            assert out[s] >= weight(q, s)
    d = sum(weight(q, s)*required(s).bit_count() for s in words)/q
    assert d == F(3699, 1000)
    for h in (F(81, 16), F(27, 32), F(313, 1528)):
        assert sum(out[s] for s in words if factor(s) == h) == {
            F(81, 16): F(6561, 10000), F(27, 32): F(2187, 10000),
            F(313, 1528): F(1252, 10000)}[h]
    # Exponentiate 10,000 times both relative entropies.
    assert F(81, 16)**6561 * F(27, 32)**2187 * F(313, 1528)**1252 < (
        (q/p)**9 * ((1-q)/(1-p)))**3699
    return d


if __name__ == "__main__":
    profiles, count, passed = qu_indices()
    print("Uniform projections, fibers, profiles:", count, passed, len(profiles))
    print("Exponential moments:", mgf(profiles))
    print("Star size factor:", star())
