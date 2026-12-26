"""Small controls for the counting arguments in anchor-spacing.md."""

from itertools import combinations, product
from math import comb


def extension():
    m, k, c = 11, 5, 4
    pairs = set(combinations(range(m), c - 2))
    seen = set()
    for coeff in product(range(m), repeat=c):
        image = {sum(a * x**j for j, a in enumerate(coeff)) % m
                 for x in range(1, k + 1)}
        if 2 * len(image) >= k:
            seen.update(combinations(sorted(image), c - 2))
    assert pairs == seen
    print(len(seen), "prescribed pairs extend")


def counts():
    trials = 0
    for m in range(2, 11):
        for k in range(1, m):
            for t in range(k, m + 1):
                # Fix the first k labels as witness and k through k+w-1 as mask.
                for w in range(m - k + 1):
                    hits = [0] * (w + 1)
                    for extra in combinations(range(k, m), t - k):
                        hits[sum(x < k + w for x in extra)] += 1
                    # Now fix the first t labels as Y and vary the mask.
                    masks = [0] * (w + 1)
                    for mask in combinations(range(m), w):
                        if all(x >= k for x in mask):
                            masks[sum(x < t for x in mask)] += 1
                    for r in range(w + 1):
                        ways = comb(t - k, r) * comb(m - t, w - r)
                        assert masks[r] == ways
                        assert hits[r] * comb(m - k, w) == ways * comb(m - k, t - k)
                        trials += 1
    print(trials, "double counts")


if __name__ == "__main__":
    extension()
    counts()
