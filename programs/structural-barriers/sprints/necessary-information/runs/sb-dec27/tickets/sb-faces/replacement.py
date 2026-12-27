"""Replay the two fixed tests of the same-residue criterion."""
from fractions import Fraction as Q
from itertools import product, combinations


def ordinary():
    sizes = (6, 4, 4, 18)
    prices = (1, 2, 1, 1)

    def cost(v):
        return sum(w*n for w, n in zip(prices, v))

    cases = {}
    for c, f, r in product((0, 6), (1, 2), (0, 3)):
        v = (c, f, r, 17-c-2*f-r)
        assert 0 < v[-1] < sizes[-1]
        assert cost(v) == 17 and sum(v) >= 15
        cases[v] = (Q(17 if c else 19, 36) * Q(8 if f == 2 else 1, 9)
                    * Q(17 if r else 10, 27))
    assert sum(cases.values()) == 1
    for j, n in enumerate(sizes):
        assert sum(v[j]*p for v, p in cases.items()) == n*Q(17, 36)
    assert cost((0, 2, 2, 12)) == cost((3, 2, 2, 9)) == 18
    for i in range(108):
        h = 55 + 108*i
        k = 26 + 51*i
        assert k*36 - h*17 == 1 < 4*k % 3
        assert k*36 - 18 == (h-1)*17 and (4*k-2) % 3 == 0
    misses = []
    for h in range(1, 109):
        k = (17*h + 35)//36
        delta = 36*k - 17*h
        if delta < k % 3:
            misses.append((h, k, delta))
            assert delta <= 1 < 4
    print("Ordinary misses (length, ceiling, surplus) in 108 lengths:", misses)

    intersections = []
    for row in product(*(range(n+1) for n in sizes)):
        if sum(row) != 15:
            continue
        intersections.append(min(sum(max(0, a+b-n) for a, b, n in zip(row, v, sizes))
                                 for v in cases))
    assert len(intersections) == 175 and max(intersections) == 3
    print("All 175 possible minimum count patterns fail on another axis.")


def restricted():
    tags = list(combinations(range(4), 2))
    mult = [3, 3, 3, 3, 2, 2]
    assert sum(mult) == 16
    # In twelfths of an integer unit, each tag has price six.
    price = [6//n for n in mult]
    stars = [tuple(n if i in tag else 0 for tag, n in zip(tags, mult))
             for i in range(4)]
    assert all(any(x > y for x, y in zip(s, t)) for s in stars for t in stars if s != t)
    hits = 0
    for v in product(*(range(n+1) for n in mult)):
        if 3 <= sum(v) <= 13:
            hits += 1
            charge = sum(p*n for p, n in zip(price, v))
            assert charge >= 6
            for s in stars:
                # If all star tags are retained, a distinguished group label
                # may also be omitted. No other ordinary label can be omitted.
                if all(n >= t for n, t in zip(v, s)):
                    assert charge - 12 >= 6
                    if v == s:
                        assert charge - 12 == 6
    for d in range(1, 201):
        h, k = 19*d+7, 16*d+6
        r = h-k
        assert r + 4*((4*r+2)//3) == h+2 and (r-1) + 4*(4*d) <= h
        assert (k*19-h*16)*12 == 4*6
    print("Checked", hits, "intermediate tag-count vectors and 200 restricted sizes.")


if __name__ == "__main__":
    ordinary()
    restricted()
