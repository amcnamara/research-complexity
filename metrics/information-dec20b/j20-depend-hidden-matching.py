"""Finite checks of matching reduction and stopped likelihoods using exact arithmetic."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def matching_test():
    # Six vertices, each edge paired with its complement.
    vertices = range(6)
    triples = list(combinations(vertices, 3))
    classes = [(e, tuple(i for i in vertices if i not in e))
               for e in triples if 0 in e]
    assert sorted(e for pair in classes for e in pair) == triples
    count = 0
    for e, g in classes:
        for signs in product([-1, 1], repeat=2):
            bias = {e: F(signs[0], 5), g: F(signs[1], 5)}
            assert sum(t in bias for t in triples if 0 in t) == 1
            for t in triples:
                observed = {bits: 0 for bits in product([-1, 1], repeat=3)}
                for x in product([-1, 1], repeat=6):
                    p = F(1, 64) * prod(1 + b * prod(x[i] for i in edge)
                                        for edge, b in bias.items())
                    observed[tuple(x[i] for i in t)] += p
                for y, p in observed.items():
                    assert p == F(1, 8) * (1 + prod(y) * bias.get(t, 0))
                    count += 1
    return count


def tree_test(b, caps):
    # Three batches of two queries. For each alternative, stop before
    # the whole batch that first crosses its own cumulative draw cap.
    n, depth = 4, len(caps)
    prior = F(1, 2**(2*depth))
    arms = range(n)
    rows = []
    for x in product([-1, 1], repeat=2*depth):
        full = [F(1)]*n
        stopped = full.copy()
        counts, used, cross = [0]*n, [0]*n, [None]*n
        before = [None]*n
        for j, cap in enumerate(caps):
            if j == 0:
                batch = (0, 1)
            elif j == 1:
                batch = (0 if x[0] > 0 else 2, 0 if x[1] > 0 else 3)
            else:
                batch = ((x[2]+1)//2, (x[3]+5)//2)
            for i in arms:
                counts[i] += batch.count(i)
                if cross[i] is None and counts[i] > cap:
                    cross[i], before[i] = j, stopped[i]
                for k, arm in enumerate(batch):
                    if i != arm:
                        continue
                    full[i] *= 1+b*x[2*j+k]
                    if cross[i] is None:
                        stopped[i] *= 1+b*x[2*j+k]
                        used[i] += 1
                assert used[i] <= cap
        rows.append((full, stopped, used, cross, before))

    def avg(f):
        return prior * sum(f(*row) for row in rows)

    for i in arms:
        assert avg(lambda a, z, *_: a[i]) == avg(lambda a, z, *_: z[i]) == 1
        assert avg(lambda a, z, u, *_: z[i]**2/(1+b*b)**u[i]) == 1
        for k in range(i):
            assert avg(lambda a, z, *_: z[i]*z[k]) == 1
        for j in range(depth):
            assert avg(lambda a, z, u, c, v: a[i] if c[i] == j else 0) == avg(
                lambda a, z, u, c, v: v[i] if c[i] == j else 0)
    for j in range(depth):
        mass = avg(lambda a, z, u, c, v: sum(a[i] for i in arms if c[i] == j))/n
        prev = 0 if j == 0 else caps[j-1]
        assert mass**2 <= (1+b*b)**prev * F(2*(j+1), n*(caps[j]+1))
    assert avg(lambda a, z, *_: (sum(z)/n - 1)**2) <= ((1+b*b)**caps[-1]-1)/n
    assert avg(lambda a, z, *_: max(z)/n)**2 <= (1+b*b)**caps[-1]/n
    return len(rows), sum(c.count(None) != n for _, _, _, c, _ in rows)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    print("observed triple atoms", matching_test())
    cases = [tree_test(b, caps) for b in (F(1, 10000), F(1, 3), F(99, 100))
             for caps in ((0, 1, 2), (1, 1, 1), (1, 2, 2), (1, 3, 6), (2, 2, 3))]
    print("paths and paths with crossing", *map(sum, zip(*cases)))
