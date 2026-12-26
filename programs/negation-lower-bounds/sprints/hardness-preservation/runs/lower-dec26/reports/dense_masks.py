"""Finite checks for dense masks and changing backgrounds. Python 3.12+."""
from itertools import combinations, product
from math import comb, factorial, prod


def probes():
    # A four-wise independent, non-product array over a three-letter alphabet.
    m, k = 3, 5
    alphabet = range(m)
    words = [x for x in product(alphabet, repeat=k) if sum(x) % m == 0]
    expansions = comparisons = bonferroni = 0
    for mask in range(1 << m):
        z = [int(mask >> i & 1) for i in alphabet]
        for fixed in range(2):
            for values in product(alphabet, repeat=fixed):
                law = [x[fixed:] for x in words if x[:fixed] == values]
                n = k - fixed
                for den, num in ((5, 3), (7, 6)):
                    # Scale each product by den**n. Keep the unexpanded suffix.
                    a = [den * value - num for value in z]
                    for d in range(1, n + 1):
                        low = rem = 0
                        for x in law:
                            left = den**n * prod(z[v] for v in x)
                            initial = sum(
                                num ** (n - i) * prod(a[x[j]] for j in s)
                                for i in range(d) for s in combinations(range(n), i)
                            )
                            tail = sum(
                                num ** (s[-1] + 1 - d) * prod(a[x[j]] for j in s)
                                * prod(den * z[v] for v in x[s[-1]+1:])
                                for s in combinations(range(n), d)
                            )
                            assert left == initial + tail
                            low += initial
                            rem += tail
                            expansions += 1
                        iid_low = sum(
                            comb(n, i) * (m * num)**(n-i) * sum(a)**i
                            for i in range(d)
                        )
                        assert low * m**n == iid_low * len(law)
                        iid_rem = (den * sum(z))**n - iid_low
                        actual = sum(prod(z[v] for v in x) for x in law)
                        assert (den**n * actual * m**n - (den * sum(z))**n * len(law)
                                == rem * m**n - iid_rem * len(law))
                        comparisons += 1
        for bad in range(1 << m):
            for x in words:
                hits = sum(bad >> v & 1 for v in x)
                allowed = prod(z[v] for v in x)
                target = int(allowed and not hits)
                for j in (1, 3):
                    low = allowed * sum((-1)**i * comb(hits, i) for i in range(j + 1))
                    assert low <= target <= low + allowed * comb(hits, j + 1)
                    bonferroni += 1
    return expansions, comparisons, bonferroni


def pairs():
    # Equality patterns, including a triple with just one available disjoint pair.
    checked = 0
    for n in range(3, 9):
        for x in product(range(3), repeat=n):
            repeated = sum(x.count(v) >= 2 for v in x)
            disjoint = sum(x.count(v) // 2 for v in set(x))
            assert disjoint >= repeated // 3
            checked += 1
    for n in range(2, 60):
        for j in range(1, n // 2 + 1):
            assert factorial(n) // (2**j * factorial(n - 2*j)) <= n**(2*j)
    return checked


def bridges():
    # Every one-coordinate transition, then sum over positions.
    count = 0
    for accumulated, old, background, inserted, mask, new in product((0, 1), repeat=6):
        gap = lambda x, y: int(x > y)
        assert gap(accumulated | mask, new) <= (
            gap(accumulated, old) + gap(old, background | inserted)
            + inserted + gap(background | mask, new)
        )
        count += 1
    return count


if __name__ == "__main__":
    print("expansions, averages, truncations", probes())
    print("collision patterns", pairs(), "bridge cases", bridges())
