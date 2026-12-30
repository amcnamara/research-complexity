"""Check the unit-price construction on all nested pairs on four fixed vertices."""

from fractions import Fraction as Q
from itertools import combinations, product


def all_complexes(k):
    # The empty face is implicit. Add a face only after all its facets.
    systems = [{frozenset([i]) for i in range(k)}]
    for size in range(2, k+1):
        for S in combinations(range(k), size):
            f = frozenset(S)
            systems += [X | {f} for X in systems if all(f - {i} in X for i in f)]
    return systems


def prices(k, stages, times):
    first = {}
    for X, t in zip(stages, times, strict=True):
        for f in X:
            if len(f) > 1 and not any(f < g for g in X):
                first.setdefault(f, t)
    result = [tuple(int(i == j) for i in range(k)) for j in range(k)]
    for f, t in first.items():
        result.append(tuple(1 if i == min(f) else 1-t if i in f else 0 for i in range(k)))
    assert all(max(map(abs, u)) == 1 and u.count(1) == 1 for u in result)
    return result


def check(k, stages, faces):
    times = [Q(1, 2*k*3**i) for i in reversed(range(len(stages)))]
    W = prices(k, stages, times)
    # Compute upper and lower certificates independently. A single cap
    # covers a face if it covers every vertex. A missed barycenter suffices
    # to prove noncoverage by the union.
    for t, X in zip(times, stages, strict=True):
        covered = {f for f in faces if any(all(1-u[i] <= t for i in f) for u in W)}
        centers = {f for f in faces if any(sum(1-u[i] for i in f) <= len(f)*t for u in W)}
        assert covered == X == centers
    return len(W)


if __name__ == "__main__":
    k = 4
    systems = all_complexes(k)
    faces = set.union(*systems)
    tests = [check(k, (X, Y), faces) for X, Y in product(systems, repeat=2) if X <= Y]
    print(len(systems), "complexes,", len(tests), "nested pairs, at most", max(tests), "prices")
