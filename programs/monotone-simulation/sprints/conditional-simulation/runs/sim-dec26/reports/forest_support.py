"""Exact controls on one group and on the logarithmic support construction."""
from fractions import Fraction
from itertools import combinations
from math import comb


def subsets(items, size):
    return map(frozenset, combinations(items, size))


def check_group():
    delta = Fraction(1, 8)
    checks = zero = 0
    for b in range(1, 11):
        sites = frozenset(range(b))
        half = b // 2
        for k in range(b + 1):
            # A representative for each eligibility set up to permutations.
            eligible = frozenset(range(k))
            for x in (0, 1):
                words = {}
                for live in sites:
                    whole = (delta if k else 1) * Fraction(1, b)
                    preferred = (1 - delta) / k if live in eligible else Fraction(0)
                    pins = sites - {live}
                    for fixed in subsets(pins, half):
                        word = fixed | ({live} if x else set())
                        data = words.setdefault(word, [Fraction(0), Fraction(0), {}])
                        data[0] += whole / comb(b - 1, half)
                        data[1] += preferred / comb(b - 1, half)
                        if preferred:
                            data[2][live] = preferred / comb(b - 1, half)
                assert len(words) == comb(b, half + x)
                assert sum(a + c for a, c, _ in words.values()) == 1
                for word, (a, c, hist) in words.items():
                    same = word if x else sites - word
                    p = Fraction(len(same), b)
                    assert 2 * p >= 1
                    count = len(same & eligible)
                    ratio = delta + (1 - delta) * count / (p * k) if k else Fraction(1)
                    assert (a + c) * len(words) == ratio
                    assert a / (a + c) == (delta if k else 1) / ratio
                    assert set(hist) == same & eligible
                    assert all(q * count == c for q in hist.values())
                    if k and not count:
                        zero += 1
                        assert c == 0 and ratio == delta
                    checks += 1
    assert zero
    print(checks, "word likelihoods and posteriors,", zero, "zero preferred densities")


def check_expansion():
    # All increasing functions of four positions via their truth tables.
    size = 16
    masks = list(range(size))
    subs = [[s for s in masks if s & x == s] for x in masks]
    functions = checks = 0
    for table in range(1 << size):
        if any(not (table >> x & 1) and any(table >> s & 1 for s in subs[x])
               for x in masks):
            continue
        functions += 1
        for x in masks:
            for eligible in masks:
                actual = any(table >> ((x & ~eligible) | s) & 1
                             for s in subs[eligible & x])
                assert actual == (table >> x & 1)
                checks += 1
    assert functions == 168
    print(functions, "increasing tables,", checks, "support substitutions")


if __name__ == "__main__":
    check_group()
    check_expansion()
