"""Small adverse cases for the analytical estimates. Uses Python 3.10+ only."""

from fractions import Fraction
from itertools import product
from random import Random


def cover_tests():
    checks = 0
    deltas = 0
    for n in range(1, 11):
        size = 1 << n
        full = size - 1
        depth = n.bit_length()
        first_zero = []
        midpoints = [[0] * size for _ in range(n + 1)]
        forced = set()
        for word in range(size):
            # Bits 0..n-1, with a virtual 1 on the left and 0 on the right.
            seq = [1] + [(word >> i) & 1 for i in range(n)] + [0]
            hits = [i for i in range(1, n+1) if seq[i] > seq[i+1]]
            if seq[1] == 0:
                hits.append(0)
            if len(hits) == 1:
                forced.add(hits[0])
            assert (hits[0] == 0) == (word == 0)
            first_zero.append(int(hits[0] == 0))
            lo, hi, steps = 0, n + 1, 0
            while hi > lo + 1:
                m = (lo + hi) // 2
                if seq[m]:
                    lo = m
                else:
                    hi = m
                steps += 1
            assert steps <= depth and lo in hits
            midpoints[lo][word] = 1
            checks += 1
        assert forced == set(range(n + 1))
        for values in midpoints:
            # Multilinear coefficients by Boolean lattice inversion.
            for i in range(n):
                for word in range(size):
                    if (word >> i) & 1:
                        values[word] -= values[word ^ (1 << i)]
            assert all(j.bit_count() <= depth or a == 0 for j, a in enumerate(values))
        if n > 6:
            continue
        for x, y, c in product(range(size), range(size), (0, full)):
            t = x ^ c
            actual = 0
            for bits in range(size):
                col = bits & (full ^ y ^ c)  # Bits in column c of u_{y,bits}.
                selected = bits & (full ^ x ^ y)
                if selected & t == t and first_zero[col]:
                    actual += (-1)**(n - bits.bit_count())
            assert actual == (int(x == y) * (-1)**(n - t.bit_count()))
            deltas += 1
    print(checks, "chain words and midpoint tests,", deltas, "differences")


def metric_tests():
    random = Random(47945)
    pairs = balls = 0
    for n in (4, 6, 8):
        for rep in range(12):
            # Paths with chords, ties, and all zero lengths in the first trial.
            metric = [[0 if i == j else 10000 for j in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(i):
                    if i == j+1 or random.randrange(4) == 0:
                        metric[i][j] = metric[j][i] = random.randrange(min(rep, 4)+1)
            vertices = range(n)
            for k, i, j in product(vertices, repeat=3):
                metric[i][j] = min(metric[i][j], metric[i][k] + metric[k][j])
            q = 2
            while q <= n//2:
                radii = [sorted(row)[q-1] for row in metric]
                previous = [sorted(row)[q//2-1] for row in metric]
                centers = []
                for v in sorted(vertices, key=radii.__getitem__):
                    if all(metric[v][c] > 4*radii[v] for c in centers):
                        centers.append(v)
                assigned = [min(centers, key=row.__getitem__) for row in metric]
                assert all(metric[v][c] <= 4*radii[v] for v, c in enumerate(assigned))
                assert all(assigned.count(c) >= q for c in centers)
                cost = sum(Fraction(metric[i][j], assigned.count(assigned[i]))
                           for i, j in product(vertices, repeat=2) if assigned[i] == assigned[j])
                assert cost <= 8*sum(radii)
                balls += 1
                # Exact numerators over all random subsets at this scale.
                totals = [[0]*n for _ in vertices]
                for mask in range(1, 1 << n):
                    f = [min(row[i] for i in vertices if mask >> i & 1) for row in metric]
                    weight = (q-1)**(n - mask.bit_count())
                    for i, j in product(vertices, repeat=2):
                        totals[i][j] += weight*abs(f[i]-f[j])
                for i, j in product(vertices, repeat=2):
                    # Test the one-direction lower bound with c = 3/32.
                    gap = min(3*radii[i], metric[i][j]) - min(3*previous[j], metric[i][j])
                    assert 32*totals[i][j] >= gap*q**n
                    pairs += 1
                q *= 2
    print(balls, "partitions and shuffle costs,", pairs, "ordered metric comparisons")


if __name__ == "__main__":
    cover_tests()
    metric_tests()
