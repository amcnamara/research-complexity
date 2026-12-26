"""Finite checks of the joint coupling, losses and conditional information."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import log2
from random import Random


def coupling(rng):
    upper = []
    cone = [sum(1 << b for b in range(16) if b & a == a) for a in range(16)]
    for mask in range(1 << 16):
        if all(mask >> i & 1 == 0 or mask & m == m for i, m in enumerate(cone)):
            upper.append(mask)
    n, incompatible = 0, 0
    for _ in range(1000):
        x, y = ([rng.randrange(16) for _ in range(4)] for _ in range(2))
        loss = max(sum(((u >> a) & 1)-((u >> b) & 1) for a, b in zip(x, y))
                   for u in upper)
        match = min(sum(a & b != a for a, b in zip(x, z)) for z in permutations(y))
        assert match == loss
        separate = max(0, *(sum((a >> i & 1)-(b >> i & 1) for a, b in zip(x, y))
                            for i in range(4)))
        incompatible += loss > separate
        n += 1
    return len(upper), n, incompatible


def payments():
    valid = wrong = 0
    for x, y in product(range(5), repeat=2):
        for z, w in product(range(x, 5), range(y, 5)):
            misses = int(x <= y)+int(z > w)
            assert y+1 <= w+misses
            wrong += misses > 0
            valid += 1
    for a in range(1, 40):
        for k in range(a//4+1):
            assert 8*(a-k)-2*a >= 4*a
    return valid, wrong


def divergence(P, Q):
    return sum(float(p)*log2(float(p/Q[k])) for k, p in P.items() if p)


def information(rng):
    checked = bad_reserves = 0
    # Programs are uniform, codes are finite random channels.
    for h in (1, 2, 3):
        alphabet = range(3)
        words = list(product(alphabet, repeat=h))
        for _ in range(40):
            mix = {}
            marginal = Counter()
            for program in words:
                weights = [rng.randrange(6)+1 for _ in range(3)]
                for code, w in enumerate(weights):
                    p = F(w, sum(weights)*len(words))
                    mix[program, code] = p
                    marginal[code] += p
            base = {(s, c): v/len(words) for c, v in marginal.items() for s in words}
            joint = divergence(mix, base)
            # value of an endpoint after this prefix for this code
            def value(c, x):
                return sum(1+(z == c) for z in x)
            P, Q = Counter(), Counter()
            gains = independent = final = F(0)
            for (s, c), mass in mix.items():
                final += mass * value(c, s)
                for i in range(h):
                    x = s[:i]
                    posterior = Counter()
                    for t in words:
                        if t[:i] == x:
                            posterior[t[i]] += mix[t, c]
                    norm = sum(posterior.values())
                    for reserve, v in posterior.items():
                        prob = mass*v/norm
                        gains += prob*(value(c, x+(reserve,))-value(c, x))
                        independent += mass*F(1, 3)*(value(c, x+(reserve,))-value(c, x))
                        # Keep the same posterior reserve in both experiments.
                        P[i, x, c, reserve, s[i]] += prob/h
                        for u in alphabet:
                            Q[i, x, c, reserve, u] += prob/(3*h)
            assert gains == final
            bad_reserves += independent != final
            assert abs(divergence(P, Q)-joint/h) < 1e-10
            def coin(key):
                _, _, c, r, u = key
                return F(1) if r == u else F(1+int(c == u), 4)
            p, q = [sum(v*coin(k) for k, v in D.items()) for D in (P, Q)]
            assert p*log2(1/q)-1 <= joint/h+1e-10
            assert divergence({0: 1-p, 1: p}, {0: 1-q, 1: q}) <= joint/h+1e-10
            checked += 1
    return checked, bad_reserves


if __name__ == "__main__":
    random = Random(202615)
    print("upper sets, couplings, coordinate tests insufficient", coupling(random))
    print("nondecreasing pairs, inaccurate pairs", payments())
    print("channels, wrong reserve failures", information(random))
