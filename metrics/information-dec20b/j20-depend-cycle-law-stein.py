"""Exact conditional score and pin checks, and finite variance comparisons."""
from fractions import Fraction as F
from math import comb
from itertools import product
from random import Random


def powerset(items):
    return [frozenset(a for i, a in enumerate(items) if m >> i & 1)
            for m in range(1 << len(items))]


def exact():
    rng = Random(301)
    cnt = nodes = 0
    for n in (3, 4, 5):
        full = frozenset(range(n))
        subs = powerset(list(range(n)))
        # Squared rational scores under signs have exactly centered log increments.
        a = [F(rng.randint(1, 5), rng.randint(1, 5)) for i in full]
        b = {(i, j): F(rng.randint(1, 7), rng.randint(1, 7))
             for i in full for j in full if i < j}
        def prod(v):
            p = F(1)
            for w in v:
                p *= w
            return p
        def spin(i, x):
            return 1 if i in x else -1
        q = {x: prod(a[i]**spin(i, x) for i in full) *
             prod(v**(spin(i, x)*spin(j, x)) for (i, j), v in b.items()) for x in subs}
        def inv(i, x):
            return a[i]**(-spin(i, x))*prod(
                v**(-spin(k, x)*spin(j, x)) for (k, j), v in b.items() if i in (k, j))
        def g(i, x):
            return spin(i, x)*inv(i, x)
        E = {x: sum(g(i, x)-spin(i, x) for i in full) for x in subs}
        for i in full:
            for x in subs:
                if i in x:
                    continue
                y = x | {i}
                assert q[x]*g(i, x)+q[y]*g(i, y) == 0
                assert q[x]*inv(i, x) == q[y]*inv(i, y)
                cnt += 1
        for x in subs:
            c = {s: sum((-1)**len(s-t)*E[t & x] for t in subs if t <= s) for s in subs}
            d = {s: sum(c[t] for t in subs if t >= s) for s in subs}
            for p in [F(1, 5), F(1, 2), F(4, 5)]:
                mean = mse = free_mse = F(0)
                for mask in subs:
                    pp = p**len(mask)*(1-p)**len(full-mask)
                    hat = sum(c[s]/p**len(s) for s in subs if s <= mask)
                    mean += pp*hat
                    mse += pp*(hat-E[x])**2
                    free = sum(g(i, x)-spin(i, x) for i in full-mask)
                    free_mse += pp*((1-p)*hat-free)**2
                    nodes += 1
                assert mean == E[x]
                assert mse == sum(((1-p)/p)**len(s)*d[s]**2 for s in subs if s)
                assert free_mse <= 2*(1-p)**2*mse + 2*p*(1-p)*sum(
                    (g(i, x)-spin(i, x))**2 for i in full)
    return cnt, nodes


def variance(L, p):
    # Multinomial counts of the three row sizes, then conditional binomial counts.
    answer = 0.
    for a in range(L+1):
        for b in range(L+1-a):
            c = L-a-b
            prob = comb(L, a)*comb(L-a, b)/3**L
            bins = [[comb(s, k)*p**k*(1-p)**(s-k) for k in range(s+1)] for s in (a,b,c)]
            v = {}
            for x, y, z in product(range(a+1), range(b+1), range(c+1)):
                w = bins[0][x]*bins[1][y]*bins[2][z]
                # Given row counts, column totals fix differences but not x.
                row = v.setdefault((x-y, y-z), [0., 0., 0.])
                row[0] += w
                row[1] += w*x
                row[2] += w*x*x
            answer += prob*sum(t-u*u/w for w,u,t in v.values())
    assert -1.e-13 < answer <= L*p*(1-p)/9+1.e-13
    return answer/L


if __name__ == "__main__":
    print("score cancellation and masks", exact())
    for p in [.25, .5]:
        ratios = [variance(L, p)/(p*(1-p)/9) for L in [1, 3, 6, 12, 24, 36]]
        assert all(x < y for x,y in zip(ratios, ratios[1:]))
        print("normalized chunk variance", p, ratios)
