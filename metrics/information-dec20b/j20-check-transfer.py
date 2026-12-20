"""Exact finite checks for one simultaneous clipped menu."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter

B = 3
laws = ((1, 0, 0), (0, F(1, 3), F(2, 3)), (0, 0, 1))
rows = (((1, 0, 0), (3, 0, 0)),
        ((0, F(1, 11), F(10, 11)), (0, 1, 2)),
        ((F(1, 2), 0, F(1, 2)), (F(1, 8), 2, F(1, 8))),
        ((1, 0, 0), (0, 0, 0)))


def certificate(p, w, sample, omitted=-1):
    m = len(sample)
    s = F(0)
    r = [F(0)]*3
    q = [F(0)]*3
    for pos, i in enumerate(sample):
        if pos == omitted:
            continue
        s += F(w[i], m)
        for j in range(3):
            v = w[i]*laws[i][j]
            r[j] += F(min(v, B*p[j]), m)
            q[j] += F(v, m)
    if s > 1:
        q = [v/s for v in q]
    else:
        q = [v+(1-s)*a for v, a in zip(q, laws[sample[0]])]
    score = sum(map(min, p, r))-max(0, s-1)
    assert sum(q) == 1 and sum(map(min, p, q)) >= score
    return score


def check(m):
    for p, w in rows:
        assert max(w) <= B and sum(w) <= 3
        samples = list(product(range(3), repeat=m))
        scores = {z: certificate(p, w, z) for z in samples}
        target = certificate(p, w, (0, 1, 2))
        bias = target-sum(scores.values())/len(samples)
        assert max(0, bias)**2 <= F(B, m)
        for j in range(m):
            for z in samples:
                assert abs(scores[z]-certificate(p, w, z, j)) <= F(w[z[j]], m)
        while len(next(iter(scores))):
            parents = {}
            for z in scores:
                u = z[:-1]
                if u in parents:
                    continue
                values = [scores[u+(j,)] for j in range(3)]
                parents[u] = avg = sum(values)/3
                assert sum((x-avg)**2 for x in values)/3 <= F(B, m*m)
            scores = parents
    print(m, len(rows)*len(samples), "score and conditional variance cases")


def learning(n):
    # Reveal an ordered list of d distinct inputs. Repetitions add no constraints.
    for d in range(n):
        posterior = Counter()
        for perm in permutations(range(n)):
            if perm[:d] == tuple(range(d)):
                posterior[perm[d]] += 1
        assert len(posterior) == n-d
        assert len(set(posterior.values())) == 1
    print(n, "permutation posterior sizes")


if __name__ == "__main__":
    for m in (1, 3, 5):
        check(m)
    learning(7)
