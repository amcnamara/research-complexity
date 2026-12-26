"""Placement counts on native six-vertex graphs and exact scalar checks."""
from itertools import combinations, permutations, product
from fractions import Fraction as F


def orbit_test():
    edges = list(combinations(range(6), 2))

    def relabel(x, p):
        return frozenset(tuple(sorted((p[i], p[j]))) for i, j in x)

    def orbit(x, perms):
        return sorted({relabel(x, p) for p in perms}, key=sorted)

    def incidence(words, finals):
        values = {sum(x <= h for h in finals) for x in words}
        assert len(values) == 1
        return values.pop()

    full = list(permutations(range(6)))
    local = [a+b for a in permutations(range(3)) for b in permutations(range(3, 6))]
    tri = [frozenset(combinations(range(j, j+3), 2)) for j in (0, 3)]
    two = [frozenset(sorted(t)[:2]) for t in tri]
    empty = frozenset()
    no = [empty, two[0], two[0] | two[1]]
    yes = [tri[0], two[0] | tri[1]]
    checks = 0
    for perms, expected in ((local, (9, 3, 1)), (full, (90, 3, 1))):
        finals = orbit(no[-1], perms)
        counts = [incidence(orbit(x, perms), finals) for x in no]
        assert tuple(counts) == expected
        assert all(not any(t <= h for t in orbit(tri[0], full)) for h in finals)
        for i in range(2):
            anchor = no[i]
            # The labelled lift fixes the previous negative graph.
            q = [anchor | (tri[i] - {e}) for e in tri[i]]
            for x in q:
                assert x in orbit(no[i+1], perms)
            assert anchor <= yes[i]
            diff = max(sum(x <= h for x in q) for h in finals)
            assert diff == 1
            assert 3*counts[i+1] <= counts[i]
            for h in finals:
                assert not yes[i] <= h
                assert len([e for e in edges if e not in h]) <= 15
                checks += 1
        print("final copies and incidence counts", len(finals), counts)
    # Without the fixed placement, the two probabilities are 4/60 and 2/60.
    y = orbit(yes[1], full)
    q = orbit(no[2], full)
    assert F(sum(no[1] <= x for x in y), len(y)) == F(1, 15)
    assert F(sum(no[1] <= x for x in q), len(q)) == F(1, 30)
    return checks


def scalar():
    # For a uniformly sampled placement passing the test, r is the
    # fraction containing each passing negative. The two lower bounds
    # on the price-limited directed gap are compared with alpha*r.
    checked = equal = only_first_fails = only_second_fails = 0
    for a, b, t in product(range(21), repeat=3):
        alpha, beta, r = F(a, 20), F(b, 20), F(t, 20)
        first = beta*r
        second = first+alpha-beta
        assert max(first, second) >= alpha*r
        checked += 1
        equal += max(first, second) == alpha*r
        only_first_fails += first < alpha*r
        only_second_fails += second < alpha*r
    return checked, equal, only_first_fails, only_second_fails


if __name__ == "__main__":
    print("tested placements", orbit_test())
    print("scalar cases, tight, first deficient, second deficient", scalar())
