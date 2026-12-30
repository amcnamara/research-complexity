"""Finite checks for the multi-scale restriction and shared, incompatible maxima."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def subsets(indices, cap):
    for size in range(1+min(cap, len(indices))):
        yield from combinations(indices, size)


def scales():
    tested = compared = 0
    for t, degree in product((2, 3, 4), range(1, 6)):
        # Exact threshold ties and one large residual group.
        w = [Q(1, t**i) for i in range(1, 6)]
        w += [(1-sum(w))/3]*3
        assert sum(w) == 1
        x = [Q(1, t**i) for i in range(degree+1)]
        high = [{j for j, a in enumerate(w) if a > y} for y in x]
        assert sum(len(h)*y for h, y in zip(high, x)) <= 2
        by_scale = [[] for _ in x]
        for row in subsets(range(len(w)), degree):
            i = max(j for j, h in enumerate(high) if len(h.intersection(row)) >= j)
            light = set(row)-high[i]
            tail = sorted((w[j] for j in light), reverse=True)
            assert len(tail) <= degree-i
            assert all(a <= x[i+k] for k, a in enumerate(tail, start=1))
            assert sum(tail) <= x[i]/(t-1)
            by_scale[i].append(light)
            tested += 1
        total = sum(map(len, by_scale))
        assert any(3*len(r) >= total*(len(h)*a+Q(1, degree+1))
                   for r, h, a in zip(by_scale, high, x))
        for i, rows in enumerate(by_scale):
            if not rows:
                continue
            q = x[i]/t
            left = sorted(set(range(len(w)))-high[i])
            samples = []
            for sample in subsets(left, len(left)):
                weight = sum(w[g] for g in sample)
                prob = q**len(sample)*(1-q)**(len(left)-len(sample))
                samples.append((set(sample), weight, prob))
            assert sum(pr for u, z, pr in samples) == 1
            for row in rows:
                live = [(z, pr) for u, z, pr in samples if row <= u]
                denom = sum(p for z, p in live)
                assert denom == q**len(row)
                assert sum(z*p for z, p in live) <= 3*q*denom
                assert sum(p for z, p in live if z <= 6*q)*2 >= denom
                compared += 1
            # Duplicate every row to force perfect correlation within a pair.
            good = max(sum(row <= u for row in rows+rows) for u, z, p in samples if z <= 6*q)
            assert good >= len(rows)*q**(degree-i)
    print("scale and conditional tests", tested, compared)


def blockers():
    # Every group contains a shared core. Its best row is always row zero
    # but a different point maximizes each observation there.
    rng = Random(13)
    n = 256
    free = set(range(n))
    columns = range(4)
    groups = [set(range(40)) | set(rng.sample(range(40, n), 95)) for _ in range(20)]
    assignments = {}
    maxima = []

    def score(axis, peak, j, state):
        a, x = state
        if axis != a:
            return Q(0)
        return (n-j)*max(0, 1-abs(x-peak)/peak)

    for h, group in enumerate(groups):
        for axis in columns:
            peak = Q(4*h+axis+1, 128)
            if group & free:
                j = min(group & free)
                assignments[j] = (axis, peak)
                free.remove(j)
            bound = max(score(axis, peak, i, assignments[i]) for i in group-free)
            assert all(n-j <= bound for j in group & free)
            maxima.append((axis, peak, group, bound))
    fixed = n-len(free)
    assert fixed <= 80
    # Check every remaining participant at its true best value and
    # samples where another row ties or attains a different peak.
    for axis, peak, group, bound in maxima:
        assert max(score(axis, peak, j, assignments[j]) for j in group-free) == bound
        assert all(score(axis, peak, j, (axis, peak)) <= bound for j in group & free)
        for _ in range(4):
            states = assignments | {j: (rng.choice(columns), Q(rng.randrange(129), 128))
                                    for j in free}
            assert max(score(axis, peak, j, states[j]) for j in group) == bound
    print("conflicting maxima", len(maxima), "fixed rows", fixed, "remaining", len(free))


if __name__ == "__main__":
    scales()
    blockers()
