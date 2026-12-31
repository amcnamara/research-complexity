"""Exact finite stress tests for the shortest-list and group bounds."""

from fractions import Fraction
from itertools import combinations, product

from checks import dot, rank


def check_slack(u=8):
    # A single three-row block has four colors. Index 0 is canonical.
    # Relax the spanning test to necessary excess and pattern conditions.
    count = optimal = 0
    for m in product(range(2*u + 1), repeat=4):
        if sum(max(0, x-u) for x in m) < u:
            continue
        if sum(x > u for x in m) == 1 and m[0] <= u:
            continue
        r = sum(m) - 2*u
        assert r >= 0 and 2*u - m[0] <= 2*r and sum(m[1:]) <= 3*r
        if not r:
            assert m == (2*u, 0, 0, 0)
            optimal += 1
        count += 1
    assert optimal == 1
    print("block", (2*u+1)**4, "profiles", count, "admissible", optimal, "optimal")


def target_trace(group, u):
    # Trace of a group projector compressed to the last u coordinates,
    # via the inverse Gram matrix. Each target occupies its own coordinate.
    a, *rest = group
    aa, ta = dot(a, a), dot(a[-u:], a[-u:])
    if not rest:
        return Fraction(ta, aa)
    b, = rest
    bb, tb = dot(b, b), dot(b[-u:], b[-u:])
    assert dot(a[-u:], b[-u:]) == 0
    det = aa * bb - dot(a, b)**2
    assert det > 0
    return Fraction(bb * ta + aa * tb, det)


def check_group_projections():
    u, scale = 8, 2**16
    # One canonical color in the direct sum of noise and target spaces.
    # The integer representatives are Vandermonde modulo 17, hence the
    # u helper columns span. The first two noise coordinates separate pairs.
    noise = [tuple(pow(j, i, 17) for i in range(u)) for j in range(1, 2*u+1)]
    target = [tuple(int(i == j) for i in range(u)) for j in range(2*u)]
    assert rank(noise[u:]) == u
    cases, worst = 0, Fraction(0)
    for k in range(4, u+1):
        for other in combinations(range(2, u), k-2):
            keep = (0, 1, *other)
            projected = [tuple(scale * x[i] for i in keep) + y for x, y in zip(noise, target)]
            # The full sum has k+u positive eigenvalues on this projection.
            assert rank(projected) == k + u
            for size in (1, 2):
                for group in combinations(projected, size):
                    worst = max(worst, target_trace(group, u))
                    cases += 1
    # Every partition has at most 2u groups. Its compression norm on
    # the target bank is bounded by the trace, hence at least u small
    # positive eigenvalues by rank and the dimension of the noise bank.
    assert 2*u * worst < Fraction(1, 512)
    print("projection", cases, "groups", "trace bound", 2*u * worst)


if __name__ == "__main__":
    check_slack()
    check_group_projections()
