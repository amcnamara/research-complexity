"""An exact two-stage example on the prescribed prices, r=2."""
from itertools import combinations, product
from math import comb
from cube import bits, g, masks

MASKS = list(masks(2))
CORNERS = list(bits(2))


def price(weight):
    # Linear readings on the two segment directions of Q.
    return tuple(sum(w * (mask[i] - mask[i + 1]) for mask, w in weight.items())
                 for i in (2, 4))


def row(direction):
    return tuple(max(0, s * x) for x in direction for s in (1, -1))


def column(z):
    return tuple(x for bit in z for x in (1 - bit, bit))


def scalar(a, b):
    return sum(x * y for x, y in zip(a, b))


def branch(d, flag, z):
    return tuple(c * a * (flag == f) for c, a in zip(row(d), column(z))
                 for f in (True, False))


def verify_table():
    # Split each negative loss into a special-word and all-other-words copy.
    # Reuse the pure target table for the rest of the positive dictionary.
    target_rows = []
    for s, t, v in product((0, 1), (0, 1), bits(6)):
        def loss(mask):
            hits = scalar(mask, v)
            actual = t * (1 - s) + (s - t) * hits + comb(hits, 2)
            assert actual == g(s + 1 - t + hits)
            return actual

        flag = (s, t, v) == (0, 1, (1, 0, 0, 0, 0, 0))
        target_rows.append((flag, {a: loss(a) for a in MASKS}))

    count = 0
    for a, b in combinations(MASKS, 2):
        for k in range(5):
            d = price({a: 4 - k, b: k})
            for z in CORNERS:
                deficit = sum(max(x, 0) for x in d) - scalar(d, z)
                assert deficit == scalar(row(d), column(z))
                payment = {f: sum(branch(d, f, z)) for f in (True, False)}
                for flag, losses in target_rows:
                    h = (4 - k) * losses[a] + k * losses[b]
                    assert h + payment[flag] == h + deficit
                    count += 1
    print(f"{count} entries on legal mixtures (endpoints repeated)")


def check_walls():
    # Mask pairs with pin 0. Weights have denominator 32.
    a, x, y, z, t = [next(b for b in MASKS if b[0] and b[i]) for i in range(1, 6)]
    stages = [{a: 32}, {a: 24, x: 8}, {a: 21, x: 7, z: 4}]
    assert [price(w) for w in stages] == [(0, 0), (8, 0), (7, 4)]
    # Starts and ends of the two paths in the word's tie domain.
    starts = [{a: 29, y: 2, z: 1}, {a: 21, x: 7, t: 4}]
    destination = price(stages[-1])
    signs, drops = [], []
    for i, start in enumerate(starts):
        d, e = price(start), price(stages[i + 1])
        assert d[i] < 0 < e[i] and d[1-i] > 0 and e[1-i] >= 0
        wall = tuple(e[i] * x0 - d[i] * x1 for x0, x1 in zip(d, e))
        assert wall[i] == 0 < wall[1 - i]
        u = tuple(int(j != i) for j in range(2))
        v = (1, 1)
        assert scalar(wall, u) == scalar(wall, v) == sum(map(abs, wall))
        for earlier in stages[:i+1]:
            old = price(earlier)
            assert scalar(old, u) == scalar(old, v) == sum(map(abs, old))
        pos_u, neg_u = (branch(destination, f, u) for f in (True, False))
        pos_v, neg_v = (branch(destination, f, v) for f in (True, False))
        mixed = tuple(p - q - r + s for p, q, r, s in zip(pos_u, neg_u, pos_v, neg_v))
        assert min(mixed) < 0 < max(mixed) and sum(mixed) == 0
        decline = tuple(c * (x0 - x1) for c, x0, x1 in zip(
            row(destination), column(u), column(v)))
        signs.append({j for j, p in enumerate(mixed) if p})
        drops.append({j for j, p in enumerate(decline) if p > 0})
        print("edge", u, v, "mixed", mixed, "negative", decline)
    assert signs[0].isdisjoint(signs[1]) and drops[0].isdisjoint(drops[1])


if __name__ == "__main__":
    verify_table()
    check_walls()
