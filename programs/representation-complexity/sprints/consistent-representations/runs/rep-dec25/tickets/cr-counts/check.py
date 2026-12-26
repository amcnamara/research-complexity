"""Independent cr-counts checks. Standard Python 3, no random seeds."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, fsum, log, log1p, sqrt


def groups(k):
    # Two groups, three labels each, with at most one permanently marked
    # site. Enumerate unordered positions within each group, then try
    # every physical pair of deletions.
    d = 2 * k
    universe = set(range(d))
    assert k in (4, 5)
    supports = Counter()
    by_restored = defaultdict(Counter)
    for first in combinations(range(d), 3):
        for second in combinations(sorted(universe - set(first)), 3):
            both = set(first + second)
            for fixed in combinations(sorted(universe - both), k - 4):
                base = both | set(fixed)
                for i, j in product(first, second):
                    truth = frozenset(base - {i, j})
                    supports[truth] += 1
                    for x in (i, j):
                        by_restored[truth | {x}][x] += 1
    assert len(supports) == comb(d, k) and len(set(supports.values())) == 1
    assert len(by_restored) == comb(d, k + 1)
    for restored, missing in by_restored.items():
        assert restored == set(missing) and len(set(missing.values())) == 1
    # Enumerate every row on the distinguished positions. For fixed T
    # it suffices to enumerate its restrictions to T.
    tests = 0
    for restored, counts in by_restored.items():
        denominator = sum(counts.values())
        for s in range(k + 2):
            for chosen in combinations(restored, s):
                hits = sum(counts[i] for i in chosen)
                cost = Q(hits, s * denominator) if s else Q(0)
                assert cost == (Q(1, k + 1) if s else 0)
                tests += 1
    print("deletions, k, layouts with deletions, supports, charges:",
          k, sum(supports.values()), len(supports), tests)


def sparse_row():
    # One tested position in each group of size three, ten independent
    # deletions. One of the admissible fixed groupings for k=20, u=1.
    r, k, b = 10, 20, 3
    values = Counter(sum(i == 0 for i in word) for word in product(range(b), repeat=r))
    T = sum(Q(num * h, r - h + 1) for h, num in values.items()) / b**r
    assert T == (1 - Q(1, b**r)) / (b - 1)
    assert Q(r, k + 1) < T < Q(1, b - 1)
    print("fixed grouping, averaged cap, fixed-group cap:", T, Q(r, k+1), Q(1, b-1))
    # For a fixed design the true averaged coefficient includes the
    # probability that the row hits the restored set.
    d = 2 * k
    row_size = r
    avg = Q(r, k + 1) * (1 - Q(comb(d-row_size, k+1), comb(d, k+1)))
    counts = sum(comb(row_size, s) * comb(d-row_size, k+1-s) for s in range(1, r+1))
    assert avg == Q(r * counts, (k + 1) * comb(d, k+1)) < Q(r, k + 1)


def parts(n, least=1):
    if not n:
        yield ()
    for size in range(least, n+1):
        for tail in parts(n-size, size):
            yield (size,) + tail


def masks():
    # Up to permutation, sign and zero padding these cover all possible
    # integer differences through eight exchanges. Add long stress cases.
    def examples():
        for t in range(1, 9):
            for left, right in product(parts(t), repeat=2):
                if left <= right:
                    yield t, left, right
        for k in (20, 64, 251, 1024):
            for j in (1, k // 2, k):
                yield k, (k,), (j,) + (1,)*(k-j)
                yield k, (j,) + (1,)*(k-j), (1,)*k

    total = 0
    for k, left, right in examples():
        w = left + tuple(-a for a in right)
        s, R = len(w), sum(i*i for i in w)
        assert sum(w) == 0 and R * s >= 4 * k**2
        # Exact coefficient counts of the signed subset-sum polynomial.
        dist = Counter({0: 1})
        for a in w:
            dist.update({z + a: count for z, count in dist.items()})
        assert sum(dist.values()) == 2**s
        assert max(dist.values()) <= comb(s, s//2)
        assert 4*sum(n*z*z for z, n in dist.items()) == R*2**s
        assert 16*sum(n*z**4 for z, n in dist.items()) == (
            3*R**2 - 2*sum(i**4 for i in w)) * 2**s
        for v in (Q(1001, 1000), Q(2), Q(k+1), Q(k**3+1)):
            # Exact lower envelope for the mean squared affinity deficit.
            gap = sum(n * z*z / (4*v + z*z) for z, n in dist.items()) / (2**s)
            assert gap >= R / (16*v + 3*R)
            total += 1
    print("integer signed difference and noise cases:", total)


def count_laws():
    # Numerical only. Check the sharp conditional angle bound with the
    # actual variances before replacing them by a common variance cap.
    comparisons = ratios = 0
    for theta in (1e-10, 1e-4, .07, .5, .97, 1-1e-4, 1-1e-10):
        p = 1 - theta
        laws = []
        for s in range(65):
            row = [comb(s, y)*theta**y*p**(s-y) for y in range(s+1)]
            assert abs(fsum(row) - 1) < 1e-12
            laws.append(row)
            if s:
                acc = s * (theta + log1p(-theta))
                for y in range(s+1):
                    assert acc <= -log1p(-theta) + 1e-11
                    ratios += 1
                    if y < s:
                        acc += log1p(-y/s) - log1p(-theta)
        for a, b in combinations(range(len(laws)), 2):
            rho = fsum(sqrt(x)*sqrt(y) for x, y in zip(laws[a], laws[b]))
            denom = (sqrt(a)+sqrt(b))**2 * p
            cap = denom / (denom + (a-b)**2 * theta)
            assert rho*rho <= cap + 2e-12
            comparisons += 1
    print("numerical affinities and log density ratios:", comparisons, ratios)


def tolerances():
    # k=20, d=40. Hold k-r marks fixed, move one mark in each of r
    # pairs. The union of the gains is among the tested directions.
    k = 20
    for r in (1, 2, 3):
        eps = Q(1, 20)
        left = (1, 0) * r
        right = (0, 1) * r
        assert Q(max(abs(a-b) for a, b in zip(left, right)), k) <= eps
        worlds = []
        for w in (left, right):
            worlds.append([Q(sum(x*y for x, y in zip(w, row)), k)
                           for row in product(range(2), repeat=2*r)])
        a, b = worlds
        gap = max(abs(x-y) for x, y in zip(a, b))
        assert gap == Q(r, k)
        midpoint = [(x+y)/2 for x, y in zip(a, b)]
        midpoint[0] += eps  # Deliberately inconsistent answer on the empty set.
        both = all(max(abs(u-v) for u, v in zip(midpoint, w)) <= eps for w in worlds)
        assert both == (r <= 2)
    print("inconsistent-list boundaries:", 3)


def budgets():
    # B denotes ln(d/k); B=k ln 2 represents d=k 2^k.
    # Stress the counting inequality over the relaxation R >= max(s,4u²/s).
    tried = 0
    minimum = float("inf")
    for k in (20, 21, 29, 100, 10000, 10**8):
        sizes = {2, 3, k//2, k, k+1, 2*k-1, 2*k}
        if k < 1000:
            sizes.update(range(2, 2*k+1))
        for e in (0, .999/k, 1/k, 1.001/k, .01, .05):
            if e > .05:
                continue
            u = max(1, k*e)
            for v in (1+1e-9, 2, sqrt(k), k/2, k, 1+k, 1+k**2, 1+k*1e10):
                for B in (log(2), log(k), k*log(2)):
                    L, H = log1p(k/v), log(k/u)
                    M = k*B/L + v*H
                    for s in sizes | {max(2, min(2*k, int(z)+j)) for z in (v, u, 2*u, sqrt(k*v))
                                      for j in (-1, 0, 1)}:
                        R = max(s, 4*u*u/s)
                        power = max(min(1, R/v), log1p(s/v))
                        cost = s*(B + max(0, log(k/s)))
                        assert M*power >= cost/5
                        minimum = min(minimum, M*power/cost)
                        tried += 1
    print("numerical budget cases, smallest ratio:", tried, round(minimum, 6))


if __name__ == "__main__":
    groups(4)
    groups(5)
    sparse_row()
    tolerances()
    count_laws()
    masks()
    budgets()
