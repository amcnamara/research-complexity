"""Exact checks for the excluded-position statement. Run with assertions on."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def check_merge(n, d):
    """Test the constant and residual coefficients for every pair of sizes."""
    f = [comb(n - k, d) for k in range(n + 1)]
    count = 0
    for i, j in combinations_with_replacement(range(1, n), 2):
        constant = i * j * (f[i] + f[j])
        if i + j <= n:
            # The two surviving one-coordinate scores have coefficients
            # j/n and i/n. The residual is counted twice in their sum.
            assert constant <= n * max(i * f[i], j * f[j])
            assert i * j <= n * max(i, j)
        else:
            # Fix the i-set and intersect it with a uniformly chosen j-set.
            total = mean = gain = 0
            for k in range(i + j - n, i + 1):
                copies = comb(i, k) * comb(n - i, j - k)
                total += copies
                mean += copies * k
                gain += copies * k * f[k]
            assert total == comb(n, j)
            assert n * mean == total * i * j
            assert n * gain >= total * constant
        count += 1
    return count


def check_shapes(n, d):
    """Count the pairs hit by every box shape, using maximal forbidden sets."""
    t = 2 * (d + 1)
    f = [comb(n - k, d) for k in range(n + 1)]
    sizes = range(1, n + 1)
    shapes = (product(sizes, repeat=t) if n == 4 else
              combinations_with_replacement(sizes, t))
    single = n ** (t - 1) * max(k * f[k] for k in sizes)
    mixed = count = 0
    for shape in shapes:
        mass = prod(shape) * sum(f[k] for k in shape)
        assert mass <= single
        if shape.count(n) < t - 1:
            mixed = max(mixed, mass)
        count += 1
    total = t * n ** t * comb(n - 1, d)
    weight = Fraction(total, single)
    assert t * d <= weight <= 4 * t * d
    if (n, d) == (4, 2):
        assert weight == t * n == 24
    print(f"n={n} d={d} shapes={count} pairs={total} best={single} "
          f"best_mixed={mixed} fractional={weight}")


def check_bits(n, d):
    """No floating logarithms, including at exact binary thresholds."""
    t, labels = 2 * (d + 1), n ** (d + 1)
    p = (labels - 1).bit_length()
    assert 2 ** (p - 1) < labels <= 2 ** p
    assert (2 ** (p - 1)) * d ** t < n ** t
    assert d * (d + 1) <= 2 * (n - 1)
    q = (n ** 3 - 1).bit_length()
    assert 2 ** (q - 1) < n ** 3 <= 2 ** q
    assert (2 ** ((n - 1).bit_length() - 1)) ** (d + 1) < labels


def check_family(tables, d):
    """Use the two promises directly to build masks of forced answers.

    At a fixed observer row, a possible projection T makes each question
    feasible if some supplier symbol in T is legal. A clash of opposite
    answer masks forces different reports to the very same reader.
    """
    n, m = len(tables[0]), len(tables)
    assert n >= d * d and m == len(set(tables)) == n ** (d + 1)
    assert all(len(v) == n and all(0 <= a < n * n for a in v) for v in tables)
    forbidden = [set(s) for j in range(d + 1) for s in combinations(range(n), j)]
    active = [sorted(set(range(n)) - s) for s in forbidden]
    forced = [[[0, 0] for _ in range(m)] for _ in range(n)]
    legal = 0
    for a, v in enumerate(tables):
        for g, label in enumerate(tables):
            answer = int(v == label)
            if not answer:
                assert sum(i == j for i, j in zip(v, label)) <= d
            for number, indices in enumerate(active):
                if not answer and any(v[i] == label[i] for i in indices):
                    continue
                marker = 1 << (number * m + g)
                for i in indices:
                    forced[i][a][answer] |= marker
                    message = i * n * n + v[i]
                    assert 0 <= message < n ** 3
                    slot, entry = divmod(message, n * n)
                    assert (label[slot] == entry) == answer
                    legal += 1
    # Different entries at ONE coordinate must occupy disjoint messages.
    widths = [len(set(column)) for column in zip(*tables)]
    assert max(widths) >= n
    cases = large = small_injective = 0
    for size in range(1, n + 1):
        for projection in combinations(range(n), size):
            masks = [[0, 0] for _ in tables]
            for i in projection:
                for pair, local in zip(masks, forced[i]):
                    pair[0] |= local[0]
                    pair[1] |= local[1]
            assert not any(zero & one for zero, one in masks)
            complete = True
            for a, b in combinations(range(m), 2):
                clash = bool((masks[a][0] & masks[b][1]) |
                             (masks[a][1] & masks[b][0]))
                assert clash == any(tables[a][i] != tables[b][i] for i in projection)
                complete &= clash
                cases += 1
            if size > d:
                assert complete
                large += 1
            elif complete:
                small_injective += 1
    print(f"n={n} d={d} labels={m} columns={widths} legal={legal} "
          f"pair_tests={cases} large_cliques={large} small_cliques={small_injective}")
    return small_injective


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    checks = sum(check_merge(n, d) for d in range(2, 9) for n in range(d*d, d*d+9))
    print("merge checks", checks)
    for shape in ((4, 2), (5, 2), (6, 2), (9, 3)):
        check_shapes(*shape)
    for d in range(2, 65):
        for n in range(d*d, d*d+33):
            check_bits(n, d)
    print("bit checks", 63 * 33)
    # Any two of the first three coordinates identify the triple.
    pairs = [(4*a+b, 4*b+c, 4*c+a, 0) for a, b, c in product(range(4), repeat=3)]
    assert check_family(pairs, 2) == 3
    # Six is not a prime power. Use polynomials modulo seven and six letters.
    poly = [tuple((a+b*i+c*i*i) % 7 for i in range(6))
            for a, b, c in product(range(6), repeat=3)]
    assert check_family(poly, 2) == 0
