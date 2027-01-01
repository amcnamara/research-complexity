"""Finite controls for FiberSize.lean using direct Boolean map comparisons."""

from itertools import permutations, product
from math import factorial


CAPS = range(4)


def compare(m):
    """Keep the projection fixed with fiber sizes m and two."""
    n = m + 2
    observations = list(product((0, 1), repeat=n))
    misses = [0 for _ in CAPS]
    generators = 0
    for first, last in product(permutations(range(m)), permutations(range(m, n))):
        g = first + last
        generators += 1
        # Test invariance under the generator, then constancy on each fiber.
        # Nothing here needs the orbit sizes or the form of a separating map.
        invariant = [q for q in observations if all(q[i] == q[g[i]] for i in range(n))]
        splits = [q for q in invariant if len(set(q[:m])) > 1 or q[m] != q[m + 1]]
        for k in CAPS:
            if splits and not any(sum(q) <= k for q in splits):
                misses[k] += 1

    assert generators == 2 * factorial(m)
    for k in CAPS:
        assert (misses[k] == 0) == (max(m, 2) <= 2 * k + 1), (m, k)
    return generators, misses


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    total = 0
    print("first fiber size | generators | misses at caps 0, 1, 2, 3")
    for size in range(1, 7):
        count, failures = compare(size)
        print(size, count, failures, sep=" | ")
        if size == 6:
            assert failures[2] == 40
        total += count
    assert total == 1746
    print(f"{total} generators, {total * len(CAPS)} generator and cap comparisons")
