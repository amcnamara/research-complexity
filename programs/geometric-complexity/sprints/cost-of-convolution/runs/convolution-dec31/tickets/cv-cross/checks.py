"""Integer checks on the fixed cross-polytope controls. Run with python3 -B."""

from itertools import combinations, product
from math import factorial


def sectors():
    pairs = 0
    for ambient in range(5, 33):
        axes = range(ambient)
        for a, b in combinations(axes, 2):
            # At common coordinates the two prescribed sign words must
            # agree somewhere and differ somewhere, even for adjacent axes.
            outside = set(axes) - {a, b}
            flipped = {(a + 1) % ambient, (b + 1) % ambient}
            assert outside & flipped and outside - flipped
            pairs += 1
    return pairs


def layers():
    cases = 0
    for d in range(4, 10):
        # All bottom/top patterns of a d-simplex. Include zero weights
        # and positive heights that differ among vertices.
        for top in product((0, 1), repeat=d + 1):
            heights = tuple(range(1, d + 2))
            for k in range(d + 1):
                mass = [h * ((i + k) % (d + 1)) for i, h in enumerate(heights)]
                removed = sum(h for h, up in zip(mass, top) if not up)
                assert sum(mass) - removed == sum(h * up for h, up in zip(mass, top))
                cases += 1
    return cases


def fixed_boxes():
    cases = 0
    for d in range(4, 10):
        # Use eighths strictly inside the open boxes before normalization.
        for point in product((5, 7), repeat=d):
            # Later box at the first contact. The other coordinates all
            # have smaller magnitude than the distinguished coordinate.
            total = sum(point)
            assert total < 16 * d and all(8 * d * x > total for x in point)
            assert all(4 < x < 8 for x in point)
            # Adjacent box swept by the prior strip. A transverse
            # coordinate equals one and the distinguished one is smaller.
            t, *rest = point
            transverse = [8, *rest]
            assert all(8 * d * x > sum(transverse) for x in transverse)
            assert 4 < t < 8 and all(4 < x < 8 for x in rest)
            cases += 1
    return cases


def ratios():
    # Floor of the squared box-to-Hadamard-volume ratio.
    for d in (4, 8, 16, 28, 29, 32, 64):
        numerator = factorial(d) ** 2
        denominator = (4 ** d) * ((d + 1) ** (d + 1))
        assert (numerator > denominator) == (d in (29, 32, 64))
        print("facet dimension", d, "squared ratio floor", numerator // denominator)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("axis pairs", sectors())
    print("layer patterns with weights", layers())
    print("paired box samples", fixed_boxes())
    ratios()
