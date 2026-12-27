"""Exhaustive one-row repair and the leading constants for 33D permitted positions."""
from itertools import product
from math import log2


def repair(word, exposed):
    # Take the first free ones needed, looking only at the fixed weight and literals.
    need = sum(word) - sum(b for b, known in zip(word, exposed) if known)
    cut = 0
    while need:
        need -= not exposed[cut]
        cut += 1
    fixes = {i for i, known in enumerate(exposed) if known and (i < cut) != word[i]}
    filled = tuple(int((i < cut) ^ (i in fixes)) for i in range(len(word)))
    assert len(fixes) <= sum(exposed)
    assert sum(filled) == sum(word)
    assert all(filled[i] == word[i] for i in range(len(word)) if exposed[i])
    return filled, len(fixes)


def inverse(rate):
    lo, hi = 0, 1
    for _ in range(52):
        mid = (lo+hi)/2
        p = mid/33
        h = -p*log2(p) - (1-p)*log2(1-p)
        if 33*h < rate:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def main():
    cases = tight = near_full = 0
    cache = {}
    for n in range(9):
        for w in product((0, 1), repeat=n):
            for seen in product((False, True), repeat=n):
                key = (sum(w), tuple(v if active else None for v, active in zip(w, seen)))
                filled, errors = repair(w, seen)
                assert cache.setdefault(key, filled) == filled
                cases += 1
                tight += 0 < errors == sum(seen)
                near_full += sum(w) >= n-1
    print(cases, 'rows with a revealed set,', tight, 'tight,', near_full, 'near full')
    for tax in (2**-16, 2**-18, 0):
        a = inverse(1-tax)
        assert .10231 < a < .10232
        print(tax, format(a, '.10f'))


if __name__ == '__main__':
    main()
