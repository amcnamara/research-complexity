"""Exact checks of prefix tests in two low-dimensional families."""
from fractions import Fraction as F
from itertools import combinations, product


def signs(k, delta):
    h = 2*delta**2/(1+2*delta**2)
    count = 0
    for pos in combinations(range(k), k//2):
        sign = [1 if i in pos else -1 for i in range(k)]
        neg = [i for i in range(k) if i not in pos]
        common = [[1-delta]+[delta*(1+b*s)/k for s in sign] for b in [1, -1]]
        rare = [[0]+[F(x == i or x == j, 2) for x in range(k)] for i, j in product(pos, neg)]
        rows = common+rare
        weights = [(1-h)/2]*2+[h/len(rare)]*len(rare)
        assert sum(weights) == 1
        # Measure one bounded feature on the original prefix.
        feat = [1, -1]+[0]*len(rare)
        moment = [sum(w*f*r[i] for r, f, w in zip(rows, feat, weights)) for i in range(1, k+1)]
        assert moment == [(1-h)*delta*s/k for s in sign]
        split = [1 if x > 0 else -1 for x in moment]
        # Reassign each positive letter uniformly in its group.
        loss = F(0)
        for r, w in zip(rows, weights):
            out = [r[0]]+[sum(v for v, b in zip(r[1:], split) if b == a)*2/k for a in split]
            assert sum(out) == 1
            loss += w * sum(abs(a-b) for a, b in zip(r, out))/2
        assert loss == h*(1-F(2,k))
        count += 1
    return count


def threshold_check(length):
    n = 2**length
    slopes = []
    for u in product([0, 1], repeat=length):
        a, b = 1, 0
        for bit in u:
            a, b = a, a*bit + 2*b
        slopes.append(a+b)
    assert slopes == list(range(1, n+1))
    count = 0
    for bias, slope in product(range(-19, 20), range(-4, 5)):
        v = [bias+slope*i for i in slopes]
        full = sum(map(abs, v))
        # Supremum over both orientations of a threshold.
        test = best = sum(v)
        best = abs(best)
        for x in v:
            test -= 2*x
            best = max(best, abs(test))
        assert full == best
        count += 1
    return count


print(sum(signs(8, F(1, d)) for d in [4, 32, 1024]), "balanced sign recoveries")
print(threshold_check(10), "signed threshold tests with 1024 distinct prefix ratios")
