"""Exact laws of the two counts, including ties, marks and hidden coarse buckets."""
from fractions import Fraction as F
from itertools import product
from math import comb


def pmf(r, p):
    return [F(comb(r, j))*p**j*(1-p)**(r-j) for j in range(r+1)]


def vote(x, y):
    return int(x <= y)+int(x < y)


def prob_x_synth(a, b):
    return sum(a[x]*b[y]*vote(x, y)/2 for x in range(len(a)) for y in range(len(b)))


def hit(r, s, lo, hi):
    # Real count has parameter s in [lo,hi]. Vary the synthetic parameter.
    a = pmf(r, s)
    return prob_x_synth(a, pmf(r, hi))-prob_x_synth(a, pmf(r, lo))


def exhaustive():
    # Enumerate all pairs of lists of uniform marks in 1..n for each side.
    # The actual bits are the indicators for the middle count.
    cases = 0
    n = 4
    for r in range(1, 4):
        draws = list(product(range(1, n+1), repeat=r))
        for w in range(n+1):
            base = positive = negative = mass = 0
            for real, synth in product(draws, repeat=2):
                x = sum(v <= w for v in real)
                y = sum(v <= w for v in synth)
                for strict in (0, 1):
                    l = ([0]+sorted(synth)+[n+1])[x+strict]
                    assert (l <= w) == (x+strict <= y)
                    base += l <= w
                    for start in (l-1, l):
                        positive += w >= start
                        negative += w > start
                    mass += 1
                    cases += 1
            assert base*2 == mass
            s = F(w, n)
            plus = hit(r, s, s, F(w+1, n)) if w < n else F(1, 2)
            minus = hit(r, s, F(w-1, n), s) if w else F(1, 2)
            assert F(positive-mass, mass) == plus
            assert F(mass-negative, mass) == minus
    return cases


def checks():
    tests = 0
    for r in (1, 2, 3, 5, 8, 12):
        for w in range(1, 8):
            s, a = F(w, 8), F(1, 512)
            eq = sum(x*x for x in pmf(r-1, s))
            assert 36*r*eq*eq >= 1
            for lo, hi in [(s-a, s), (s, s+a)]:
                jump = hit(r, s, lo, hi)
                assert r*a*(eq-(r-1)*a)/2 <= jump <= r*a*max(pmf(r, s))
                tests += 1
    return tests


def conditional():
    # Actual small depth-two OR-of-ANDs. The later draws are fresh given
    # bucket t, but have probability indexed by t, not a common average.
    N, K, k, r = 32, 3, 2, 3

    def tails(w):
        z = [(1+F(w, N)-F(j, K+1))/2 for j in range(1, K+1)]
        return [F(1)]+[1-(1-p**k)**(2**k) for p in z]+[F(0)]

    totals = []
    for w in range(N+1):
        t = tails(w)
        ans, gains = 0, [0, 0]
        for i in range(K+1):
            j = min(i+1, K)
            s, mass = t[j], t[i]-t[i+1]
            x = pmf(r, s)
            ans += mass*prob_x_synth(x, x)
            gains[0] += mass*(hit(r, s, s, tails(w+1)[j]) if w < N else F(1, 2))
            gains[1] += mass*(hit(r, s, tails(w-1)[j], s) if w else F(1, 2))
        assert ans == F(1, 2) and min(gains) > 0
        totals.extend(gains)
    return len(totals), float(min(totals))


if __name__ == "__main__":
    print("enumerated modes", exhaustive())
    print("collision bounds", checks())
    print("conditional gains and minimum", *conditional())
