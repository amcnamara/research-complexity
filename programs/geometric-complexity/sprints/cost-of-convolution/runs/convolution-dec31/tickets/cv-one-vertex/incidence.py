"""Fixed finite sets only. No optimization or target presentation."""

from collections import Counter
from itertools import combinations, product
from math import comb


def subsets(options):
    for length in range(len(options) + 1):
        yield from combinations(options, length)


def degree_test(n, traces, marked):
    """Check both degrees, (14), and deletion of repeated and constant sets."""
    v = tuple(1 << i for i in range(n))
    whole = (1 << n) - 1
    # A complete family of patterns, including duplicates and constants.
    rows = (whole, 0) + tuple(whole ^ x for x in v) * 2
    m = {t: tuple(z for z in marked if t & z == t) for t in traces}
    deg = Counter(x for t in traces for x in v if x & t)
    same = Counter((x, m[t]) for t in traces for x in v if x & t)
    bad = 0
    for t in traces:
        restricted = whole
        for mask in m[t]:
            restricted &= mask
        restricted_rows = {z & restricted for z in rows} - {restricted, 0}
        result = restricted
        for z in restricted_rows:
            if t & z == t:
                result &= z
        assert result == t
        small = False
        for x in v:
            if x & t:
                d = sum(1 for z in set(rows) - {whole, 0} if z & x)
                d0 = sum(1 for z in restricted_rows if z & x)
                assert deg[x] <= 2**d and same[x, m[t]] <= 2**d0
                small |= 4 * n * deg[x] < len(traces)
                small |= 4 * n * 2**len(marked) * same[x, m[t]] < len(traces)
        bad += small
    assert 2 * bad <= len(traces)
    return bad


def main():
    # Disjoint-pair marginal and layer weights, including the empty row.
    pairs = 0
    for g in range(1, 9):
        total = 0
        for i in range(1 << g):
            disjoint = sum((i & t) == 0 for t in range(1 << g))
            assert disjoint == 1 << (g - i.bit_count())
            total += disjoint
        assert total == 3**g
        pairs += total
    # All nonempty trace families, all two marked patterns on three members.
    cases = 0
    for traces in subsets(range(1, 8)):
        if traces:
            for marked in product(range(8), repeat=2):
                degree_test(3, traces, marked)
                cases += 1
    # Rare vertices and rare common marked patterns really can occur.
    traces = tuple(range(1, 256)) + (256, 257)
    dropped = degree_test(9, traces, (255,))
    assert dropped == 2
    # Menu union bound at the mass threshold 1/8, with exact integers.
    for t in range(1, 101):
        assert sum(comb(t, j) * 8**j for j in range((t + 1)//2)) < 8**t
    print(f"{pairs} disjoint pairs, {cases} marked families, "
          f"{dropped} rare traces on 9 members, 100 menu bounds")


if __name__ == "__main__":
    main()
