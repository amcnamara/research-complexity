"""Check the labelled baseline and factorial extraction, independent of graph parsing."""
from itertools import permutations
from math import comb, factorial


def baseline(n):
    if n == 1:
        return 0
    return n * sum((-1)**j * comb(n-1, j) * (1 << comb(n-1-j, 2))
                   for j in range(n))


def main():
    # Separate every graph by its set of vertices of positive degree.
    no_isolates = [1]
    for i in range(1, 101):
        no_isolates.append((1 << comb(i, 2)) - sum(
            comb(i, j) * no_isolates[j] for j in range(i)))
    for n in range(1, 102):
        assert baseline(n) == (n * no_isolates[n-1] if n > 1 else 0)
    print("switch class matched recurrence at 101 sizes")

    # For the ends example the canonical second order has (m-1)! choices.
    for m in range(1, 8):
        n = 44 + 3*m
        # Placement of the singleton labels and the three unordered data sets.
        slots, rem = divmod(factorial(n), factorial(m)**3)
        assert not rem
        fixed_sets = factorial(m)**3 * factorial(m-1)
        support = baseline(n) - slots*fixed_sets
        assert 0 < support < baseline(n)
        assert divmod(baseline(n)-support, factorial(n)) == (factorial(m-1), 0)
    print("fixed sets to labelled graphs for seven source sizes")

    # Every bit vector from a formula using only the first point.
    for n in range(1, 7):
        words = list(permutations(range(n)))
        for mask in range(1 << n):
            b = mask.bit_count()
            hits = [(mask >> w[0]) & 1 for w in words]
            assert sum(hits) == factorial(n-1) * b
            pairs = sum(hits) * (len(words) - sum(hits)) * 2
            assert pairs == 2*b*(n-b)*factorial(n-1)**2
            assert (pairs > 0) == (len(set(hits)) == 2)
            if n >= 2:
                changed = sum(h and not ((mask >> w[1]) & 1)
                              for w, h in zip(words, hits, strict=True))
                assert changed == b*(n-b)*factorial(n-2)
    print("all possible start sets at sizes one through six")


if __name__ == "__main__":
    main()
