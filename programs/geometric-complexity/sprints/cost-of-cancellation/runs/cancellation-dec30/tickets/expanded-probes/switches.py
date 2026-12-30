"""Integer and rational checks for the selector switches. No optimization oracle."""

from fractions import Fraction as F
from itertools import combinations, permutations, product


def gaps(t, m):
    n = t + m
    gap = t * (2*m*m - m + 2) + 2*m - 4
    selector = m * gap
    payload = t * (gap - n*(m-1))
    assert min(selector, payload) > 4*(n-1)
    assert 4*n*(n*n+1) > (2*n-1)*(m*m+1) + 3*n-1
    return selector, payload


def margins(t, m):
    """By relabeling it suffices to test the initial t selectors."""
    n = t + m
    positive, negative = gaps(t, m)
    p = m*m+1
    count = 0
    for menu in product(permutations(range(m)), repeat=t):
        totals = [-p]*t + [-1]*m
        for i, j in combinations(range(n), 2):
            pair = (-2*p if j < t else 2 if i >= t
                    else -2 * menu[i].index(j-t) - 1)
            totals[i] += pair
            totals[j] += pair
        coefficients = [sum(totals)-n*x for x in totals]
        assert coefficients[:t] == [positive]*t
        assert max(coefficients[t:]) <= -negative
        assert sum(coefficients) == 0
        count += 1
    return count


def high_branch():
    """At binary columns all product inequalities recover ordinary counts."""
    n = 6
    pairs = list(combinations(range(n), 2))
    found = [0, 0, 0]
    for s, x in product(product((0, 1), repeat=n), repeat=2):
        l = sum(a*b for a, b in zip(s, x, strict=True))
        found[min(l, 2)] += 1
        if l <= 1:
            assert all(x[j] <= 1-s[j] for j in range(n) if not s[j]*x[j])
            continue
        within = sum(s[i]*s[j]*x[i]*x[j] for i, j in pairs)
        across = sum((s[i]+s[j]-2*s[i]*s[j])*x[i]*x[j] for i, j in pairs)
        assert l <= 2*within and 2*(sum(x)-l) <= across
    return found


def boxes():
    """Both ends of each interval, with the second product nested in the first."""
    grid = [F(j, 4) for j in range(5)]

    def ends(a, b):
        return {max(0, a+b-1), min(a, b)}

    count = 0
    for i, j, x in product(grid, repeat=3):
        for u, v in product(ends(i, x), ends(j, x)):
            for b, s, t in product(ends(j, u), range(2), range(2)):
                error = abs(s-i) + abs(t-j)
                assert abs(b-s*t*x) <= error
                assert abs((u+v-2*b) - abs(s-t)*x) <= 3*error
                count += 1
    return count


def conflict():
    """One switch tie, then the common triangle witness on every five-label graph."""
    for k in range(3, 21):
        n = 2*k
        scores = [sum(1 if (i < k) != (j < k) else -(n*n+1)
                      for j in range(n) if i != j) for i in range(n)]
        assert all(sum(scores)-n*row == 0 for row in scores)
        assert sum(1 for i, j in combinations(range(n), 2) if i < k <= j) == k*k
    pairs = list(combinations(range(5), 2))
    triples = [set(combinations(a, 2)) for a in combinations(range(5), 3)]
    eligible = 0
    for flags in product((0, 1), repeat=len(pairs)):
        graph = {p for p, present in zip(pairs, flags, strict=True) if present}
        if not all(t & graph for t in triples):
            continue
        eligible += 1
        for size in (3, 4, 5):
            for word in combinations(range(5), size):
                edges = set(combinations(word, 2))
                assert graph & edges and any(t <= edges for t in triples)
    return eligible


if __name__ == "__main__":
    print("parameter pairs", sum(bool(gaps(t, n-t))
                                 for n in range(5, 201) for t in range(1, n-1)))
    print("menus", sum(margins(t, n-t) for n in (5, 6) for t in range(1, n-1)))
    print("branches", high_branch(), "nested endpoints", boxes())
    print("eligible graphs", conflict())
