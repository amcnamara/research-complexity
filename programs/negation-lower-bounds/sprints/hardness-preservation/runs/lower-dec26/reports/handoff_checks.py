"""Finite checks of error propagation and clause-side choices only."""
from fractions import Fraction
from itertools import product
from math import comb, factorial, log2, prod


def falling(x, j):
    return prod(x-i for i in range(j))


def padding():
    profiles = coefficients = sharp = 0
    for p in range(10):
        for d in range(6):
            for c in product((-1, 0, 1), repeat=d+1):
                if not any(c):
                    continue
                profiles += 1
                roots = 0
                for x in range(p+d+1):
                    y = sum(t*comb(p, x-j) for j, t in enumerate(c) if 0 <= x-j <= p)
                    z = sum(t*falling(x, j)*falling(p+d-x, d-j) for j, t in enumerate(c))
                    assert factorial(x)*factorial(p+d-x)*y == factorial(p)*z
                    roots += int(y == 0)
                    coefficients += 1
                assert roots <= d
                sharp += int(roots == d)
    print("profiles, coefficients, profiles attaining root bound", profiles, coefficients, sharp)


def entropy(p):
    return sum(-float(q)*log2(q) for q in (p, 1-p) if q)


def clauses():
    # States 0, 1, 2 mean only raw fails, only regional fails, neither fails.
    points = list(product(range(3), repeat=2))
    choices = list(product(range(2), repeat=2))  # 0 raw, 1 regional
    profiles = cases = 0
    for mask in range(1, 1 << len(points)):
        support = [x for j, x in enumerate(points) if mask >> j & 1]
        n = len(support)
        weights = []
        expected = 0.0
        for column in zip(*support):
            a, b = column.count(0), column.count(1)
            raw = Fraction(b, a+b) if a+b else Fraction(1, 2)
            weights.append((raw, 1-raw))
            expected += (a+b)*entropy(raw)/n
        law = [prod(weights[i][j] for i, j in enumerate(y)) for y in choices]
        assert sum(law) == 1
        passes = [{x for x in support if all(a != b for a, b in zip(x, y))}
                  for y in choices]
        z = [sum(q for q, group in zip(law, passes) if x in group) for x in support]
        assert min(z) > 0
        assert abs(-sum(log2(v) for v in z)/n - expected) < 1e-12
        for m in range(1, 4):
            best = max(len(set().union(*groups)) for groups in product(passes, repeat=m))
            covered = sum(1-(1-v)**m for v in z)
            assert sum(min(1, m*v) for v in z) <= 2*covered <= 2*best
            for s in range(4):
                assert sum(v*m*2**s >= 1 for v in z) <= 2**(s+1)*best
                cases += 1
        profiles += 1
    print("accepting supports, list and tail cases", profiles, cases)


if __name__ == "__main__":
    padding()
    clauses()
