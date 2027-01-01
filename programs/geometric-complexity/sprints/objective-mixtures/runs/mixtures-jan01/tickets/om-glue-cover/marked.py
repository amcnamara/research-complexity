"""Marked partial matchings. Integer scores in units of 1/(4k)."""
from itertools import combinations, product, permutations
from collections import Counter


def score(m, d, y, k, sign):
    x = Counter()
    for (a, b), v in y.items():
        x[a] += v
        x[b] += v
    assert sum(x[i] for i in range(m)) == sum(x[i+m] for i in range(m)) == k
    for e, v in y.items():
        assert 0 <= v <= d[e]
    def edge(i, j):
        z = 1 if (i < m) == (j < m) else -1
        return 4*d[i, j]+sign*z*(x[i]+x[j]-2*y[i, j])
    return {u: sum(edge(i, j) for i, j in combinations(u, 2))
            for u in combinations(range(2*m), 3)}


def segment_checks(m):
    # Test the entire list of segment intersections between unmarked
    # permutations and permutations with any nonempty marked subset.
    Ps = [tuple(enumerate(p)) for p in permutations(range(m, 2*m))]
    count = 0
    for left, right in product(Ps, repeat=2):
        for k in range(1, m+1):
            d = Counter(left*(k-1) + right)
            for marks in combinations(right, k):
                y = Counter(marks)
                for sign in (-1, 1):
                    for u, v in score(m, d, y, k, sign).items():
                        first = [x for x in u if x < m]
                        if len(first) in (0, 3):
                            assert abs(v) <= 2*k
                        else:
                            a = sum(d[e] for e in combinations(u, 2))
                            assert v <= 4*k and (v == 4*k) == (a == k)
                        count += 1
    return count


def patterns(m):
    rows = cases = 0
    for p in permutations(range(m, 2*m)):
        edges = tuple(enumerate(p))
        opts = {(i, s): score(m, Counter(edges), Counter([edges[i]]), 1, s)
                for i in range(m) for s in (-1, 1)}
        seen = Counter()
        for triple in combinations(range(m), 3):
            for a, b in product(range(2), repeat=2):
                choices = (0, a, b)
                def physical(flip):
                    return tuple(sorted(p[i] if x ^ flip else i for i, x in zip(triple, choices)))
                test = physical(0)
                assert all(v[test] == v[physical(1)] for v in opts.values())
                best = [key for key, val in opts.items() if val[test] == 2]
                assert len(best) == (3 if not (a or b) else 1)
                if not (a or b):
                    seen.update(best)
                rows += 1
        assert all(seen[i, 1] == (m-1)*(m-2)//2 for i in range(m))
        cases += 1
    return cases, rows


def zero_test():
    # Slots [0,free) can change bank between physical copies.
    # A zero score vector requires a homogeneous atom, and every
    # position in it to be capable of being the minority elsewhere.
    count = 0
    for free in range(1, 4):
        for tail in product(range(2), repeat=3-free):
            bank = [prefix+tail for prefix in product(range(2), repeat=free)]
            for size in range(1, 1+len(bank)):
                for supp in combinations(bank, size):
                    if any(len(set(a[:free])) > 1 for a in supp):
                        continue
                    if any(len(set(a)) == 1 for a in supp):
                        assert any(all(x.count(x[j]) != 1 for x in supp) for j in range(3))
                    count += 1
    return count


if __name__ == "__main__":
    print("scores", {m: segment_checks(m) for m in (2, 3, 4)})
    print("pairings and pattern rows", {m: patterns(m) for m in (3, 4, 5)})
    print("supports avoiding two free opposite-bank endpoints", zero_test())
