"""Rational checks. Preserve h=2^(-L) in exponent form at extreme scales."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

ONE = F(1)


def prices():
    pairs = scales = decisions = 0
    for m in (2, 3, 4, 8, 16, 32, 64):
        q = 1024*(m+1)
        ds = [F(1, q**i) for i in range(1, m+1)]
        for i, d in enumerate(ds):
            l = d.denominator**2
            assert d*d*l == 1 and d <= F(1, 64)
            # h <= 2d since 2^l >= l. eta = h_M/16 <= h_i/16.
            assert ONE/l <= 2*d <= F(1, 2)
            assert (1+d)*(1-2*d) <= 1
            assert d + d*2*d*l < 3
            # dimensionless upper bound after dividing by eta*c
            slack = ds[-1]*(F(1, 64) + F(4, 256) + F(8, 1024))
            weight = (1-d/2)*(1+d)
            assert weight*(1-d/8) > 1+slack
            assert ONE + F(1, 16*1024) + F(2, 16) <= 2
            z = d/8*(l-1)-1
            assert 16*d*z >= 1
            for earlier in ds[:i]:
                assert earlier/4*z >= F(q, 64) > 4*m+3
                pairs += 1
            scales += 1
            # x = rho*a/eta, y = 1-g. Include both threshold equalities.
            for t, u in product(range(9), repeat=2):
                x = d*t/4
                y = d*u/4
                if -2*x + (1-y)*(1+d) > 1:
                    assert x < d and y < d
                    assert x + y*2*d*l < 3
                decisions += 1
    return pairs, scales, decisions


def flags(s, ds):
    # G, B1, B2. A small instance uses q=4 to enumerate all flag words.
    probs = [F(s, 2)] + [F(1, 2**(d.denominator**2)) if s else 2*d for d in ds]
    for values in product((0, 1), repeat=3):
        prob = ONE
        for v, p in zip(values, probs):
            prob *= p if v else 1-p
        if prob:
            yield values, prob


def coupling():
    ds = (F(1, 4), F(1, 16))
    draws = [list(flags(s, ds)) for s in (0, 1)]
    costs = [8] + [1+d for d in ds]
    paths = defaults = 0
    stops = set()
    for words, mask in product(product(range(3), repeat=2),
                               product((0, 1), repeat=2)):
        laws = [defaultdict(F) for _ in range(3)]
        for (v, pa), (w, pb) in product(*(draws[s] for s in mask)):
            tape = (v, w)
            # Choose a tape-dependent threshold. Final arm always fits.
            def sent(k):
                return tuple(row[0] if i == 0 else int(i > k or not row[i])
                             for i, row in zip(words, tape))

            def length(k):
                return sum(costs[i]*b for i, b in zip(words, sent(k)))

            budget = length(2) + (v[0]+w[1])
            k = next(j for j in range(3) if length(j) <= budget)
            stops.add(k)
            ideal = tuple(s*b for s, b in zip(mask, sent(2)))
            raw = tuple(s*b for s, b in zip(mask, sent(k)))
            answer = tuple(a*b for a, b in zip(raw, ideal))
            assert answer == ideal
            for law, key in zip(laws, (ideal, answer, raw)):
                law[key] += pa*pb
            paths += 1
        assert laws[0] == laws[1]
        defaults += laws[0] != laws[2]
        # Check product of requested one-letter probabilities.
        for key in product((0, 1), repeat=2):
            expected = ONE
            for i, s, b in zip(words, mask, key):
                prob = F(1, 2) if i == 0 else 1-F(1, 2**(ds[i-1].denominator**2))
                expected *= s*prob if b else 1-s*prob
            assert expected == laws[1][key]
    assert stops == {0, 1, 2} and defaults > 0
    return paths, defaults


if __name__ == "__main__":
    print("prior pairs, scales, threshold checks:", prices())
    print("flag paths, laws changed if all sent payloads are reported:", coupling())
