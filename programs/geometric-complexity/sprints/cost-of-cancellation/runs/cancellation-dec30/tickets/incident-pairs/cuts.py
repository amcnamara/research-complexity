"""Finite checks for the two polyhedral comparisons in cuts.md.
Only three nodes (or six independent literal nodes) are used.
"""
from itertools import combinations, product

I = range(3)
E = tuple(combinations(I, 2))


def pair_and_layer():
    # Units of 1/8, so each cut is specified by the discrete common level.
    tests = 0
    for x, y in product(range(9), repeat=2):
        for z in range(max(0, x+y-8), min(x, y)+1):
            cost = sum(y < r <= x for r in range(1, 9))
            assert cost == max(0, x-y) <= x-z
            assert x+y-abs(x-y) == 2*min(x, y)
            assert x+y-8+abs(x+y-8) == 2*max(0, x+y-8)
            tests += 1
    return tests


def triangle():
    # All three singleton probabilities 1/2, pair values zero. Every
    # edge has disagreement one, while a binary triangle cuts at most two.
    t, z = (1, 1, 1), (0, 0, 0)  # in halves
    assert all(max(0, t[i]+t[j]-2) <= v <= min(t[i], t[j]) for (i, j), v in zip(E, z))
    assert sum(t[i]+t[j]-2*v for (i, j), v in zip(E, z)) == 6
    assert max(sum(x[i] != x[j] for i, j in E)
               for x in product((0, 1), repeat=3)) == 2
    # All three lower pair constraints also bind, forcing unique singles.
    assert all(t[i]+t[j] == 2+v for (i, j), v in zip(E, z))


def doubled():
    count = 0
    for a, b, c, d in product(range(5), repeat=4):
        # Literal coordinates are in quarters and x and y in eighths.
        x, y = a+4-b, c+4-d
        assert abs(x-y) <= abs(a-c)+abs(b-d)
        assert abs(x+y-8) <= abs(a-d)+abs(b-c)
        if a+b == c+d == 4:
            assert abs(x-y) == abs(a-c)+abs(b-d)
            assert abs(x+y-8) == abs(a-d)+abs(b-c)
        count += 1
    return count


def three_pairs():
    # Complete list of 3^6 prices in {-1,0,1}. Check the doubled
    # graph for every binary choice of the six literal sides.
    count = 0
    for price in product((-1, 0, 1), repeat=6):
        h, w = price[:3], price[3:]
        twice_mu = [2*h[i]+sum(v for e, v in zip(E, w) if i in e) for i in I]
        # Four times the value. Independent pairs at the two extremes.
        upper = max(2*sum(v*t for v, t in zip(h, x)) +
                    2*sum(v*(min(x[i], x[j]) if v >= 0 else max(0, x[i]+x[j]-2))
                          for (i, j), v in zip(E, w))
                    for x in product(range(3), repeat=3))
        best = None
        for bits in product(range(2), repeat=6):
            r, s = bits[:3], bits[3:]
            value = 2*sum(max(0, -v) for v in w)
            value += sum(t*(a+1-b) for t, a, b in zip(twice_mu, r, s))
            for (i, j), v in zip(E, w):
                value -= max(0, v)*(abs(r[i]-r[j])+abs(s[i]-s[j]))
                value -= max(0, -v)*(abs(r[i]-s[j])+abs(s[i]-r[j]))
            best = value if best is None else max(best, value)
            count += 1
        assert best == upper
    return count


if __name__ == "__main__":
    triangle()
    print("pair triples", pair_and_layer(), "literal tuples", doubled(),
          "cut and price pairs", three_pairs())
