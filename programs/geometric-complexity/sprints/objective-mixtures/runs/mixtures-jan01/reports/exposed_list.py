"""Exposed-list identity on the r=2 fixed common-winner display."""
from itertools import combinations, product


def main():
    pairs = list(combinations(range(6), 2))
    d = len(pairs)
    unit = [tuple(int(i == j) for i in range(d)) for j in range(d)]
    prices = unit + [tuple(a+b for a, b in zip(i, j)) for i, j in combinations(unit, 2)]
    prices += [(1,)*d, (2, 1)+(1,)*(d-2), (1, 2)+(1,)*(d-2),
               (10**40+1, 10**40)+(1,)*(d-2)]
    # Numerators only, with denominator sum(row). Auxiliary support
    # on the pair simplex is max(0,w_1-w_2).
    count = ties = losers = 0
    for s, t, *bits in product(range(2), repeat=8):
        g = []
        for a, b in pairs:
            j = bits[a]+bits[b]
            g.append(t*(1-s)+(s-t)*j+j*(j-1)//2)
        assert all(0 <= c <= 3 for c in g)
        for side in (0, 1):
            # Fixed column. G gives the upper slacks in the scaled box.
            # The remaining two entries are the segment slacks.
            f = g + [3*side, 3*(1-side)]
            for w in prices:
                price = w[0]-w[1]
                mult = list(w) + [max(-price, 0), max(price, 0)]
                paid = sum(a*b for a, b in zip(f, mult))
                target = sum(a*b for a, b in zip(g, w))
                deficit = max(0, price)-side*price
                assert paid == target+3*deficit
                count += 1
                ties += int(price == 0)
                losers += int(deficit > 0)
    # An omitted vertex -e_3 is tied on w_3=0 with w_1<=w_2.
    # Its translate by the third coordinate word is outside the scaled box.
    g3 = [int(a in pairs[2] and b in pairs[2]) for a, b in pairs]
    assert tuple(g3) == unit[2] and -3-g3[2] < -3
    print(len(prices), "prices,", count, "entries,", ties, "segment ties,", losers, "strict losers")


if __name__ == "__main__":
    main()
