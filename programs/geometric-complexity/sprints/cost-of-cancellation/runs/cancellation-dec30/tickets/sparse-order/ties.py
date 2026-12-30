"""Exhaust the fixed n=4 table, including the multiplicity of the spurious ties."""
from itertools import permutations, product


def replay():
    # Four directed successor links, then the two diagonals. In this order
    # the products have indices 01,12,23,30,02,13.
    links = ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3))
    states = [(e, a, b) for e, a, b in product(range(2), repeat=3)
              if e + max(a, b) <= 1]
    orders = list(product(permutations((1, 3)), repeat=2))
    good = [set() for _ in orders]
    extra = [set() for _ in orders]
    total = 0
    for x in product(range(2), repeat=4):
        for flags in product(states, repeat=6):
            # All spare rewards are strictly positive and their choices independent.
            total += 1
            loss = 0
            pairs = []
            for (i, j), (e, a, b) in zip(links, flags, strict=True):
                loss += 2 - 2 * e - a - b + (a != x[i])
                pairs.append(b * x[j])
            p01, p12, p23, p30, p02, p13 = pairs
            base = 5 * (x[0] + x[1] - 2 * p01) + x[2] + x[3] + 2 * p23
            for k, ((a, b), (c, d)) in enumerate(orders):
                gain = base - a * p02 - b * p30 - c * p12 - d * p13
                assert gain <= 5 * (1 + loss)
                if gain == 5 * (1 + loss):
                    if loss == 0:
                        good[k].add((x, flags))
                    else:
                        extra[k].add((x, flags, loss, gain))
    assert total == 250000 and all(len(g) == 6 for g in good)
    assert len(set(map(frozenset, good))) == 4
    x = (1, 1, 0, 0)
    rest = tuple((1 - x[i], x[i], x[i]) for i, _ in links[1:])
    bad = {(x, (s,) + rest, 1, 10) for s in [(1, 0, 0), (0, 1, 0)]}
    for g, err in zip(good, extra, strict=True):
        assert err == bad
        assert all(all(2 * e + a + b == 2 for e, a, b in f) for _, f in g)
    print(total, "states,", len(good), "lists, 6 genuine + 2 false displays per list")
    print("Extra mixed assignments per list at scale 5:", 1 + (4 - 1))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    replay()
