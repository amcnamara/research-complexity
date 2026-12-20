"""Exact finite controls. No numerical LP package required."""
from fractions import Fraction as F
from math import comb, factorial, isqrt, perm


def column(m, b):
    weights = [comb(m, i)**3 * b**(3*i) * (m-b)**(3*(m-i)) for i in range(m+1)]
    return weights, sum(weights)


def check_columns():
    checked = neighbors = 0
    for m in (8, 32, 81, 128, 192):
        s = m+1
        width = isqrt(isqrt(s))
        end = next(i for i in range(s+1) if i**3 >= s*s)
        for b in range(s):
            p, mass = column(m, b)
            checked += 1
            assert p[b] == max(p) and mass > 0
            for a, x in enumerate(p):
                d = min(a, m-a)
                if d < 4 or not x:
                    continue
                sign = 1 if b >= a else -1
                for t in range(1, isqrt(d)+1):
                    assert 9000*p[a+sign*t] >= x
                    neighbors += 1
            q = p[end:s-end]
            if q:
                blocks = [q[i:i+width] for i in range(0, len(q), width)]
                osc = sum(max(group)-min(group) for group in blocks)
                assert osc <= 2*max(q)
                discrepancy = sum(abs(len(group)*u-sum(group))*F(1, len(group))
                                  for group in blocks for u in group)
                assert discrepancy <= width*osc
    print("Columns and adjacent comparisons", checked, neighbors)


def check_moments():
    cases = 0
    for t in (8, 12, 18):
        for u, v in ((0, 1), (1, 1), (1, 6), (3, 2), (7, 0)):
            terms = [(a, b, comb(t, a)*comb(t-a, b)*u**a*v**b*(7-u-v)**(t-a-b))
                     for a in range(t+1) for b in range(t+1-a)]
            for j in range(1, 5):
                cases += 1
                e1 = sum(w*perm(a, j) for a, b, w in terms)
                e2 = sum(w*perm(a, j)**2 for a, b, w in terms)
                cross = sum(w*perm(a, j)*perm(b, j) for a, b, w in terms)
                assert e1 == perm(t, j)*u**j*7**(t-j)
                assert e2 == sum(comb(j, z)**2 * factorial(z) * perm(t, 2*j-z)
                                 * u**(2*j-z)*7**(t-2*j+z) for z in range(j+1))
                assert cross == perm(t, 2*j)*(u*v)**j*7**(t-2*j)
                assert cross <= perm(t, j)**2*(u*v)**j*7**(t-2*j)
    print("Fixed-batch factorial checks", cases)


def check_costs():
    # Interior groups plus endpoint singletons. Use an intentionally coarse
    # grouping to make loss of within-bin information visible at small size.
    s = 18
    bins = [[0]] + [list(range(i, i+4)) for i in range(1, s-1, 4)] + [[s-1]]
    cols = []
    for b in range(s):
        p, mass = column(s-1, b)
        cols.append([F(x, mass) for x in p])
    costs = 0
    for b in range(s):
        for c in range(s):
            q = [(x+2*y)/3 for x, y in zip(cols[b], cols[c])]
            u = [sum(q[i] for i in g)/len(g) for g in bins]
            w = [F(0)]*s
            for g, z in zip(bins, u):
                w[g[0]] = z*len(g)
            assert sum(w) == 1
            exact = sum(abs(x-y) for x, y in zip(w, q))
            surrogate = sum(abs(w[i]-z) for g, z in zip(bins, u) for i in g)
            bias = sum(abs(q[i]-z) for g, z in zip(bins, u) for i in g)
            assert abs(exact-surrogate) <= bias
            # Rw and Rq agree. Replacing w by its flat version would return zero.
            assert all(sum(w[i] for i in g) == z*len(g) for g, z in zip(bins, u))
            if b == c == 8:
                assert surrogate > 1
            # Discard only labels within each light group, keeping the multiplicities.
            cost = F(0)
            for g, z in zip(bins, u):
                heavy = [i for i in g if w[i] > F(1, 3)]
                cost += sum(abs(w[i]-z) for i in heavy)
                light = [3*w[i] for i in g if i not in heavy]
                cost += sum(light.count(x)*abs(x-3*z)/3 for x in set(light))
            assert cost == surrogate
            costs += 1
    print("Mixture costs and coarsening controls", costs)


if __name__ == "__main__":
    check_columns()
    check_moments()
    check_costs()
