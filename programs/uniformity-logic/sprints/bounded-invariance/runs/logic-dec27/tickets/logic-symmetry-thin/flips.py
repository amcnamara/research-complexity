"""One-edge perturbations and word-extension collisions."""
from itertools import combinations, product
from collections import Counter

from graphs import Roles, build, count


def flips():
    book = Roles(2)
    g, _ = build(book, 2, 86, reverse=True)
    n = len(g)
    assert count(g, book) == (2, [book.m+2])
    stats = Counter()
    # At fixed full populations the number of edges is fixed for this
    # source: each order has one cut per row and exactly one row is last.
    for i, j in combinations(range(n), 2):
        g[i] ^= {j}
        g[j] ^= {i}
        x, scores = count(g, book)
        assert scores[0]**2 < n
        stats[x, scores[0]] += 1
        g[i] ^= {j}
        g[j] ^= {i}
    print("flips", sum(stats.values()), "vertices", n, "profiles", sorted(stats.items()))


def extensions():
    # Four possible prefix words over two groups, last letter fixed.
    # A child has a specified subset of parent neighbors. Give it the
    # inherited coordinates of the first neighbor if there is one.
    # Any different neighbor violates copying at a certified endpoint.
    prefixes = list(product(range(2), repeat=2))
    hits = loose = total = 0
    for m in range(1, 5):
        for masks in product(range(16), repeat=m):
            total += 1
            if any(not any(mask >> i & 1 for mask in masks) for i in range(4)):
                continue
            loose += 1
            ok = True
            for mask in masks:
                assigned = [p for i, p in enumerate(prefixes) if mask >> i & 1]
                if assigned:
                    for p in assigned:
                        for i in range(2):
                            for root in (0, 1):
                                if (p[i] == root) != (assigned[0][i] == root):
                                    ok = False
            if ok:
                assert sorted(masks) == [1, 2, 4, 8]
                hits += 1
    assert hits == 24 and loose > hits
    print("extension matrices", total, "coverage alone", loose, "also copy", hits,
          flush=True)


if __name__ == "__main__":
    extensions()
    flips()
