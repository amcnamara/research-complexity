"""Finite checks of interchange, freezing one exterior and selective revelation."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product


def exchange():
    checks = 0
    for G in range(1, 6):
        order = tuple(range(G+1))
        states = Counter()
        for perm in permutations(order):
            for mask in range(1 << G):
                for j in range(G):
                    active = (mask >> j) & 1
                    k = G if active else j
                    def context(m, pi, pivot):
                        return tuple('A' if (m >> r) & 1 else
                                     ('E' if pi.index(r) < pi.index(pivot) else 'S')
                                     for r in range(G) if r != j)

                    def flip(m, pi):
                        return (m ^ (1 << j),
                                tuple(j if i == G else G if i == j else i for i in pi))

                    m2, p2 = flip(mask, perm)
                    assert flip(m2, p2) == (mask, perm)
                    original = context(mask, perm, k)
                    assert original == context(m2, p2, j if active else G)
                    states[j, original] += 2*active-1
                    checks += 1
        assert all(v == 0 for v in states.values())
    print("marker interchanges", checks)


def lists(paths, A, output, b):
    # Optimal hit mass after revealing all other groups, counting multiplicity.
    hit = {}
    for j in A:
        by = defaultdict(Counter)
        for z in paths:
            by[z[:j]+z[j+1:]][output(z)] += 1
        hit[j] = Fraction(sum(c for f in by.values() for _, c in f.most_common(b)), len(paths))
    return hit


def adaptive(paths, A, output, b, w, tau):
    # Decide the next exposed location from the first exposed value.
    first, *others = sorted(A)
    leaves = defaultdict(Counter)
    for z in paths:
        seen = [first]
        if len(others) >= 2:
            seen.append(others[z[first] % len(others)])
        key = tuple((j, z[j]) for j in seen)
        leaves[key][output(z)] += 1
    omitted = {key: A - {j for j, _ in key} for key in leaves}
    correct = {key: sum(c for _, c in freq.most_common(b)) for key, freq in leaves.items()}
    for j in A:
        missed = sum(correct[key] for key in leaves if j in omitted[key])
        assert missed <= tau*len(paths)
    unseen = min(sum(w[j] for j in omitted[key]) for key in leaves)
    assert unseen * sum(correct.values()) <= sum(w[j] for j in A)*tau*len(paths)
    return len(leaves)


def selection():
    configs = steps = leaves = 0
    for q in (4, 5, 6):
        original = list(product(range(q), repeat=4))
        for cap, b, w, extra in product(range(q), (1, 2), ((2, 3, 4, 1), (1, 1, 1, 1)),
                                        (1, 2, 3, 4, 5)):
            def output(z):
                return sum(z[:3])+min(z[0], z[3], cap)

            paths = original
            A = set(range(4))
            total = sum(w)
            tau = Fraction(2*b+extra, 2*q)
            if tau >= 1:
                continue

            def value(points, active):
                h = lists(points, active, output, b)
                return sum((tau-h[j])*w[j] for j in active), h

            pot, hit = value(paths, A)
            if pot*4 < tau*total:
                continue
            while any(hit[j] > tau for j in A):
                j = next(j for j in A if hit[j] > tau)
                smaller = A - {j}
                options = []
                for x in range(q):
                    subset = [z for z in paths if z[j] == x]
                    p, h = value(subset, smaller)
                    options.append((p, h, subset))
                assert sum(p for p, _, _ in options)/q == pot + w[j]*(hit[j]-tau)
                new, hit, paths = max(options, key=lambda option: option[0])
                assert new > pot
                A, pot = smaller, new
                steps += 1
            assert 4*sum(w[j] for j in A) >= total
            leaves += adaptive(paths, A, output, b, w, tau)
            configs += 1

    # This transcript has average one-guess mass below 1/2 for each coordinate.
    # Conditional on the other coordinate being zero it has mass one.
    points = list(product(range(5), repeat=2))
    assert all(t < Fraction(1, 2) for t in lists(points, {0, 1},
                                                lambda z: z[0]*z[1], 1).values())
    assert {x*y for x, y in points if y == 0} == {0}
    assert configs > steps > 0 and leaves > configs
    print("selections", configs, "freezes", steps, "adaptive leaves", leaves)


if __name__ == "__main__":
    exchange()
    selection()
