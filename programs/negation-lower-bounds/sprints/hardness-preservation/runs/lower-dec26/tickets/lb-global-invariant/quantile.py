"""Small exhaustive checks of the quantile interval and local invariance tests."""
from itertools import combinations, product, permutations


def rows(n, k):
    for f in range(2):
        # Ranks are listed in decreasing order, with repetitions.
        from itertools import combinations_with_replacement
        for vals in combinations_with_replacement(range(k), n):
            yield tuple(2*r+f for r in reversed(vals))


def check_pairs(n, k):
    laws = list(rows(n, k))
    t = 2*k-1
    table = {r: [sum(v >= i for v in r) for i in range(1, t+1)] for r in laws}
    checks = strict = 0
    for p, q, r, s in product(laws, repeat=4):
        left, left2, right, right2 = map(table.get, (p, q, r, s))
        intervals = set()
        # Left masses 1/4 and 3/4, right masses 1/3 and 2/3.
        # diff is measured in units 1/(12*n).
        gap = 0
        for a, b, c, d in zip(left, left2, right, right2):
            intervals.update(range(max(c, d), min(a, b)))
            diff = 3*(a+3*b)-4*(c+2*d)
            assert 12*(min(a, b)-max(c, d)) <= diff
            gap = max(gap, diff)
        bad = {j for j in range(n) if min(p[j], q[j]) > max(r[j], s[j])}
        assert bad == intervals
        assert len(bad)*12 <= t*gap
        strict += bool(bad)
        checks += 1
    print("Pairs and pairs excluding a quantile", checks, strict)


def check_orbits():
    v = 4
    pairs = list(combinations(range(v), 2))
    graphs = range(1 << len(pairs))
    group = list(permutations(range(v)))

    def image(x, pi):
        return sum(1 << pairs.index(tuple(sorted((pi[i], pi[j]))))
                   for a, (i, j) in enumerate(pairs) if x & (1 << a))

    # The target in this control is TRIANGLE. A labelled star count gives rank.
    def score(x):
        g = {e for a, e in enumerate(pairs) if x & (1 << a)}
        f = any(set(combinations(triple, 2)) <= g for triple in combinations(range(v), 3))
        return 2*sum(0 in e for e in g)+int(f)

    data = [[score(image(x, pi)) for pi in group] for x in graphs]
    orbit = [min(image(x, pi) for pi in group) for x in graphs]
    cases = good = 0
    for cols in product(range(0, 24, 4), repeat=3):
        for j in range(3):
            word = [sorted((r[c] for c in cols), reverse=True)[j] for r in data]
            assert all(word[x] % 2 == score(x) % 2 for x in graphs)
            for root in set(orbit):
                members = {x for x in graphs if orbit[x] == root}
                cases += 1
                if len({word[x] for x in members}) > 1:
                    continue
                good += 1
                for i in range(1, 8):
                    count = sum(val >= i for val in data[root])
                    if word[root] >= i:
                        assert 3*count >= (j+1)*24
                    else:
                        assert 3*count <= j*24
    print("Lists, addresses and orbit tests, invariant cases", cases, good)


if __name__ == "__main__":
    check_pairs(4, 2)
    check_pairs(3, 3)
    check_orbits()
