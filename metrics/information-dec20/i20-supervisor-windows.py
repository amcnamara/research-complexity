"""Exact audit of overlapping duplicate windows. Integer capacities in quarter units."""
from collections import Counter
from fractions import Fraction
from itertools import product


def packing(cost, gap):
    n = len(cost)
    f, h = [0], [0]
    for t in range(1, n):
        f.append(cost[t] + min(f[max(0, t-gap):]))
        if t >= gap:
            h.append(min(f[-gap:]))
    y = [b-a for a, b in zip(h, h[1:])]
    assert min(y, default=0) >= 0 and sum(y) == min(f[-gap:])
    for t in range(1, n):
        assert sum(y[max(0, t-gap):t]) <= cost[t]
    return y


def test_profiles():
    tests = 0
    for n in range(2, 10):
        for inner in product((0, 1, 4), repeat=n-1):
            for gap in range(1, n+1):
                y = packing((0,) + inner, gap)
                # Independent shortest-cover test by enumerating internal boundary masks.
                if n <= 7:
                    assert sum(y) == min(
                        sum(c*b for c, b in zip(inner, bits))
                        for bits in product((0, 1), repeat=n-1)
                        if all(any(bits[j:j+gap]) for j in range(n-gap)))
                tests += 1
    print('profile and gap pairs', tests)


def test_words(cost, gap):
    n = len(cost)
    y = packing(cost, gap)
    m = gap//2
    payloads = list(product((0, 1), repeat=m))
    sources = [[None]*(4-v)*len(payloads) + payloads*v for v in y]
    # Collapse equal source outcomes before enumeration.
    choices = [Counter(source).items() for source in sources]
    laws = [Counter() for _ in range(n)]
    first = Counter()
    for draw in product(*choices):
        weight = 1
        for _, multiplicity in draw:
            weight *= multiplicity
        for t, law in enumerate(laws):
            w = [0]*n
            for i in reversed(range(len(draw))):
                x = draw[i][0]
                if x is not None and not i < t <= i+gap:
                    w[i:i+gap+1] = (1,) + x + x + (0,)*(gap-2*m)
            law[tuple(w)] += weight
            if t == 0 and 1 in w:
                i = w.index(1)
                x = tuple(w[i+1:i+1+m])
                assert w[i+1+m:i+1+2*m] == list(x)
                first[i, x] += weight
    total = laws[0].total()
    inactive = Fraction(1)
    for i, v in enumerate(y):
        for x in payloads:
            assert Fraction(first[i, x], total) == inactive*v/(4*len(payloads))
        inactive *= Fraction(4-v, 4)
    for t, law in enumerate(laws[1:], 1):
        rows, cols = Counter(), Counter()
        for w, a in law.items():
            rows[w[:t]] += a
            cols[w[t:]] += a
        assert law.total() == total and len(rows)*len(cols) == len(law)
        assert all(a*total == rows[w[:t]]*cols[w[t:]] for w, a in law.items())
        assert 4*(laws[0]-law).total() <= cost[t]*total
    print('window loads', y, 'first flag probability', 1-inactive, 'cuts', n-1)


if __name__ == '__main__':
    test_profiles()
    test_words((0, 1, 2, 3, 4, 4, 4, 3, 2, 1), 4)
    test_words((0, 1, 2, 3, 3, 3, 2, 1, 1), 3)
    test_words((0, 0, 4, 4, 4, 0, 4, 4, 0), 2)
