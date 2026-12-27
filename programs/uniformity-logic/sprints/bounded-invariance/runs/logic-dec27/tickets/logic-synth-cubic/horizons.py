"""Check first-bad scales and the direction of each through-bound reduction."""
from bisect import bisect_right
from itertools import product

from dictionary import L, N


def frozen(n):
    return N((n+2)**8)


def slow(s):
    length = s+1
    return 2*length+(2*length+1)*(1 << length)


def plateaus():
    # Slow first-failure schedule from the pinned length comparison.
    for s in (*range(500), 1024, 65536):
        v = slow(s)
        assert v > s and s+2 <= L(v) <= L(v)**2
        assert frozen(v-1) < frozen(v) < frozen(v+1)
        assert slow(s+1) > v
    # An overrun at the actual stop remains disqualifying through larger horizons.
    for t in range(1, 200):
        cells = L(t)**2+1
        later = 2**L(t)
        assert later > t and L(t)**2 < cells <= L(later)**2
    print("502 delayed stops, 199 actual-time boundary probes")


def timing():
    maps = {
        'doubling': lambda m: 2*m,
        'frozen': frozen,
        'short': lambda m: N((m+2)**5),
        'walk': lambda m: 4*(m+2)**5,
        'square': lambda m: 2*(m+2)**10,
        'list': lambda m: (m+1)+L(4*(m+1))+(m+2)*(1+2*L(4*(m+1))*(2+L(4*(m+1)))),
        'cyclic': lambda m: N((m+1+2)**64),
    }
    tests = 0
    for name, f in maps.items():
        seq = [f(m) for m in range(8)]
        assert seq == sorted(set(seq)), name
        horizons = {h for n in seq for h in (n-1, n, n+1) if h >= 0}
        for wrong in product((False, True), repeat=len(seq)):
            def joint(count):
                return not any(wrong[:count])
            images = {j for flag, j in zip(wrong, seq, strict=True) if flag}
            for h in horizons:
                expected = not any(length <= h for length in images)
                assert expected == joint(bisect_right(seq, h)), name
                tests += 1
            for i, h in enumerate(seq):
                assert joint(i+1) == (not any(length <= h for length in images))
    print(f"{len(maps)} maps, {tests} through-bound comparisons")


if __name__ == '__main__':
    plateaus()
    timing()
