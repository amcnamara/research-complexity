"""Finite checks for group sampling, disagreement charges and biased equations."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import exp, log2, sqrt
from random import Random


def parameters():
    g = Q(65, 100)**24/2
    e = 2*Q(34, 100)**24
    assert 128*e/g < Q(1, 4096)
    assert (Q(2, 3)-Q(1, 150))**24 > g
    # All exponents here are in units of log F.
    rate, width, identity, heavy = 3, 24, 180, 84
    delta, list_exp, norm_exp = rate * width, 366, 2000
    assert 2*delta < identity-1
    assert 2*identity + 1 < list_exp
    assert 2*norm_exp > list_exp+2*heavy
    assert delta < 78 < heavy
    assert heavy * 4 < 10**6 and identity * 8 < 10**6
    assert -log2((1+5*sqrt(2)/8)/2)/32 > norm_exp/10**6
    print("128e/g", float(128*e/g), "tail exponent", 2*delta, "length exponent", identity-1)


def routes():
    # Two routes per trial. A one means selection of that field.
    checked = 0
    cost = Counter()
    for actual, other in product(range(2), repeat=2):
        for n in range(1, 4):
            for S in product(range(4), repeat=n):
                selected = {s for s in (0, 1) if all((z >> s) & 1 for z in S)}
                for x, y in product(range(2**n), repeat=2):
                    def observations(ans, hits):
                        return {(k, ans) for k, z in enumerate(S)
                                if ((z >> ans) & 1) and ((hits >> k) & 1)}
                    if observations(actual, x) != observations(other, y):
                        continue
                    for s in selected:
                        bad_left = s == actual and x == 0
                        bad_right = s == other and y == 0
                        checked += 1
                        if actual != other:
                            assert bad_left or bad_right
                            cost[bad_left, bad_right] += 1
    # Without soundness a report can carry both signs, even though the
    # actual signs differ and each true positive was reported.
    shared = {(0, 0), (0, 1)}
    assert all((0, b) in shared for b in (0, 1))
    # One signed name per layout. Dropping the common-layout hypothesis
    # allows both tests to be correct while their XOR is the wrong mask.
    # Values here are already signed, with sign zero in both trials.
    ref, mask = (0, 1), (0, 0)
    assert (ref[0] ^ (ref[1] ^ mask[1])) != mask[0]
    print("selected trials with identical reports", checked, "disagreement charges", dict(cost))


def arrays():
    # Exact enumeration of bias for repeated equations. Do not assume
    # distinct probe answers or independent equations.
    gen = Random(819)
    n, G, t = 8, 3, 5
    tested = 0
    repeated = 0
    for _ in range(40):
        maps = [gen.sample(range(n), n) for _ in range(t)]
        a = gen.sample(range(n), 5)
        b = a[1:] + a[:1]
        wire = []
        costs = Counter()
        for j, k in zip(a, b):
            flip = gen.randrange(2)
            for f in maps:
                v, w = f[j], f[k]
                assert v != w
                costs[v] += 2*G
                costs[w] += 2*G
                copies = gen.randrange(2*G+1)
                wire += [(v, w, flip)] * copies
                repeated += int(copies >= 2)
        def excess2(P):
            return sum(1 if (((P >> v) ^ (P >> w)) & 1) == c else -1 for v, w, c in wire)
        scores = [excess2(x) for x in range(2**n)]
        assert sum(scores) == 0
        for v in range(n):
            assert max(abs(scores[x] - scores[x ^ (1 << v)]) for x in range(2**n)) <= 2*costs[v]
        denom = sum(u*u for u in costs.values())
        for x in set(scores):
            if x > 0:
                observed = sum(u >= x for u in scores)/len(scores)
                assert observed <= exp(-x*x/(2*denom)) + 1.e-15
                tested += 1
    print("enumerated tails", tested, "repeated equations", repeated)


if __name__ == "__main__":
    parameters()
    routes()
    arrays()
