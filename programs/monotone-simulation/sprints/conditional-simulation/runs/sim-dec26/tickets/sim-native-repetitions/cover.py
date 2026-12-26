"""Finite tests of the vertex-cover counting argument, with exact fractions."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb


def experiment(v, prefix, noise, eps, threshold):
    # First prefix memberships appear on the cover. Opposite it are
    # bits for other vertices and, for pairs among them, private sites.
    # Two permanent cover sites meet the private sites. Within the cover
    # we also allow data links between two directly represented vertices.
    k = (v+1)//2
    edges = list(combinations(range(v), 2))
    private = [e for e in edges if e[0] >= prefix]
    groups = defaultdict(list)
    for x in combinations(range(v), k):
        groups[tuple(i for i in x if i < prefix)].append(frozenset(x))

    stats = Counter()
    for fixed, words in groups.items():
        direct = [e for e in edges if all(i in fixed for i in e)] * 2
        links = {j: [(i, j) for i in fixed]*2 for j in range(prefix, v)}
        links.update({e: [e, e] for e in private})
        active, errors = {}, {}
        for x in words:
            extra = [e for e in private if not set(e) <= x][:noise]
            active[x] = (set(x) - set(fixed)) | set(extra) | {
                e for e in private if set(e) <= x}
            on = direct + [e for r in active[x] for e in links[r]]
            assert set(combinations(sorted(x), 2)) <= set(on)
            errors[x] = sum(not set(e) <= x for e in on)
            assert errors[x] == 2*len(extra)
            stats["spurious"] += errors[x]

        def marginals(cell):
            return [F(sum(i in x for x in cell), len(cell)) for i in range(v)]

        def energy(cell):
            return sum(p*p for p in marginals(cell))

        def test_cell(cell, depth):
            posterior = marginals(cell)
            uncertain = {i for i, p in enumerate(posterior) if p <= 1-eps}
            for site, data in links.items():
                yes = [x for x in cell if site in active[x]]
                mass = F(len(yes), len(cell))
                if mass < eps:
                    continue
                good = {i for pair in data for i in pair if i in uncertain
                        and F(sum(i not in x for x in yes), len(cell)) <= eps**2/2}
                if len(good) < threshold:
                    continue
                no = [x for x in cell if site not in active[x]]
                assert no
                gain = mass*energy(yes) + (1-mass)*energy(no) - energy(cell)
                assert gain >= len(good)*eps**3/4
                stats["splits"] += 1
                test_cell(yes, depth+1)
                test_cell(no, depth+1)
                return
            bad = F(sum(errors[x] for x in cell), len(cell))
            unresolved = F(sum(comb(len(uncertain & x), 2) for x in cell), len(cell))
            assert unresolved <= (len(edges)*2*eps + 2*bad/eps**2
                                  + 2*len(links)*comb(threshold, 2))
            stats["extra_bits"] += depth*len(cell)
            stats["leaves"] += 1
            stats["words"] += len(cell)

        test_cell(words, 0)
    assert stats["words"] == comb(v, k)
    assert stats["extra_bits"] * threshold * eps**3 <= 4*v*stats["words"]
    return stats


if __name__ == "__main__":
    total = Counter()
    for size in range(5, 11):
        for left in (0, size//2, size):
            for extra in (0, 2):
                for cutoff in (F(1, 8), F(1, 4)):
                    total.update(experiment(size, left, extra, cutoff, 2))
    assert total["splits"] and total["spurious"]
    print(dict(total))
    for size in range(128, 10_001):
        k = (size+1)//2
        m, n = comb(k, 2), comb(size, 2)
        pool = (size-k)*(k-2)
        assert 10*(2*n//3 - m) <= 9*pool
    assert 2 * F(9, 10)**8 < 1
    print("filler fractions checked through v=10000")
