"""Exact tests of whole-face deletion and the four-point lift directions.

Use the actual u=2 alphabet, with a spare bit. The tiny instance tests
the reduction, independently of the asymptotic length hypothesis.
"""
from itertools import product

WORDS = range(1024)  # x0, x1, y0, y1, spare, then U
CORNERS = tuple((1 << i | 1 << (2 + j), 1 << i, 1 << (2 + j), 0)
                for i, j in product(range(2), repeat=2))


def mixed(f, corners):
    xy, x, y, zero = corners
    return f(xy) - f(x) - f(y) + f(zero)


def value(w, a, z):
    # The displayed value is four times the price.
    d = a[0] * (w & 1) + a[1] * ((w >> 1) & 1) - (w >> 5)
    return d * (z[0] * ((w >> 2) & 1) + z[1] * ((w >> 3) & 1) - 4 * d)


def choose_copy(w):
    return (w ^ (w >> 2)) & 1


def run():
    # Use two nonnegative variables per word with total mass one.
    # At each probe pick one copy and put all weight on that index.
    # The output may also include any fixed translate. A separate
    # nonnegative ray and a free line are invisible in the display.
    # The selected probe on the ray has coordinate w^2 + 3.
    support = sorted({w for corner in CORNERS for w in corner})
    dictionary = {
        (w, k): tuple(mixed(lambda t: -int((t, choose_copy(t)) == (w, k)), c)
                      for c in CORNERS)
        for w in support for k in (0, 1)
    }
    ray = tuple(mixed(lambda t: -t*t-3, c) for c in CORNERS)
    assert all(ray)
    assert any(not any(d) for d in dictionary.values())
    assert all(mixed(lambda _: 1, c) == 0 for c in CORNERS)
    ray_id = (None, None)
    rows = set(product(WORDS, (0, 1))) | {ray_id}
    cases = 0
    for a in product(range(16), repeat=2):
        for z in [(0, 0), (2, -1), (-1, 2), (-3, 0)]:
            scores = [value(w, a, z) for w in WORDS]
            win = [w for w in WORDS if scores[w] == 0]
            assert max(scores) == 0
            assert sorted(w % 32 for w in win) == list(range(32))
            assert 0 in win
            # A positive mixture using both copies of every winner,
            # with ray value one, leaves exactly these tight rows.
            # At copy zero of word zero and ray value zero, all but
            # one of 2049 inequalities are tight.
            strict_somewhere = set(product(win, (0, 1))) | {ray_id}
            active = rows - strict_somewhere
            at_origin = rows - {(0, 0)}
            whole = len(active)
            representative = len(at_origin)
            assert whole == 1984 and representative - whole == 64
            assert ray_id in at_origin and ray_id not in active
            kept = [w for w, _ in (rows - at_origin)]
            assert max((w >> 4) & 1 for w in kept) == 0
            assert max((w >> 4) & 1 for w in win) == 1
            got = tuple(sum(-scores[w] * d[j] for (w, k), d in dictionary.items()
                            if (w, k) in active) for j in range(4))
            assert got == tuple(x * y for x in a for y in z)
            assert got == tuple(mixed(scores.__getitem__, c) for c in CORNERS)
            cases += 1
    # At the boundary a nonzero discrepancy ties. Removing a register
    # bit prevents the child x=(1,1) from attaining zero discrepancy.
    boundary = [w for w in WORDS if value(w, (1, 0), (4, 0)) == 0]
    assert len(boundary) > 32 and 5 in boundary
    short = [w for w in range(512) if value(w, (15, 15), (0, 0)) == 0]
    assert {w & 3 for w in short} == {0, 1, 2}
    print(cases, "prices,", cases * len(WORDS), "word scores")
    print("tight on whole preimage", whole, "at representative", representative)
    print("ray column", ray, "boundary winners", len(boundary),
          "short register winners", len(short))


if __name__ == "__main__":
    run()
