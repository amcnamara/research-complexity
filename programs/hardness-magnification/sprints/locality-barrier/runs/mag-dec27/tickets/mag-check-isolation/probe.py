"""Finite tests of isolation on small fibers. No asymptotic extrapolation."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb


def reduce_row(v, basis):
    """Rows and their pivot positions are packed as bits, one bit per word."""
    while v and (p := v.bit_length() - 1) in basis:
        v ^= basis[p]
    return v


def degrees(n, words):
    """First degree whose evaluation row space contains each point vector."""
    columns = [sum(((x >> i) & 1) << j for j, x in enumerate(words))
               for i in range(n)]
    basis = {}
    remaining = set(range(len(words)))
    for d in range(n + 1):
        for subset in combinations(range(n), d):
            row = (1 << len(words)) - 1
            for i in subset:
                row &= columns[i]
            v = reduce_row(row, basis)
            if v:
                basis[v.bit_length() - 1] = v
        isolated = {j for j in remaining if not reduce_row(1 << j, basis)}
        for j in isolated:
            yield words[j], d
        remaining -= isolated
        if not remaining:
            return
    raise AssertionError("full multilinear span did not isolate all points")


def packing(x, words):
    """Maximum number of pairwise disjoint nonempty changes in this fiber."""
    best = {0: 0}
    for y in words:
        change = x ^ y
        if not change:
            continue
        for used, count in list(best.items()):
            if not (change & used):
                mask = used | change
                best[mask] = max(best.get(mask, 0), count + 1)
    return max(best.values())


def test(rows, cols, modulus=None):
    # One bit per edge of a simple complete bipartite graph.
    n = rows * cols
    if rows == 1:
        first = second = [list(range(n))]  # identical single-part control
    else:
        first = [list(range(i * cols, (i + 1) * cols)) for i in range(rows)]
        second = [list(range(j, n, cols)) for j in range(cols)]
    fibers = defaultdict(list)
    for x in range(1 << n):
        bits = [(x >> i) & 1 for i in range(n)]
        if modulus is None:
            key = tuple(sum(bits[i] for i in part) % 3 for part in first + second)
        else:
            left = tuple(any(bits[i] for i in part) for part in first)
            right = tuple((sum(((-1) ** i) * bits[i] for i in part) % modulus) % 4
                          for part in second)
            key = left + right
        fibers[key].append(x)
    spectrum, gaps = Counter(), Counter()
    for words in fibers.values():
        if rows == cols == 3 and modulus is None and 0b100010001 in words:
            # Each permutation has two completions per occupied edge across
            # the six words, and two fixed edges select a unique permutation.
            assert len(words) == 6
            assert all(sum(x >> i & 1 for x in words) == 2 for i in range(n))
            assert all(packing(x, words) == 1 for x in words)
            assert set(dict(degrees(n, words)).values()) == {2}
        for x, d in degrees(n, words):
            spectrum[d] += 1
            if not x:
                at_zero = (len(words), d)
            if modulus is None:
                # Disjoint changes combine for sums. This need not hold for OR.
                p = packing(x, words)
                assert p <= d
                gaps[d - p] += 1
                # For each choice of multipliers, some row must match at
                # most d times. One row relation equates the two totals.
                num_rows = 3 ** (len(first) + len(second) - 1)
                volume = sum(comb(n, k) * 2 ** (n - k) for k in range(d + 1))
                assert num_rows * volume >= 3 ** n
    assert sum(spectrum.values()) == 1 << n
    if modulus is not None:
        assert at_zero == (1, 0)
    if rows == cols == 3 and modulus is None:
        assert at_zero == (2, 1)
    print((rows, cols, modulus), len(fibers), at_zero,
          sorted(spectrum.items()), sorted(gaps.items()))


if __name__ == "__main__":
    # Calibration on the whole cube and a single point.
    assert set(dict(degrees(5, list(range(32)))).values()) == {5}
    assert list(degrees(5, [19])) == [(19, 0)]
    print("(rows, cols, OR/sum modulus or None for residues)",
          "fibers (zero fiber size, degree) degree_counts gap_counts")
    test(1, 9)
    test(3, 3)
    test(3, 4)
    test(4, 4)
    test(3, 3, 3)
    test(3, 3, 6)
