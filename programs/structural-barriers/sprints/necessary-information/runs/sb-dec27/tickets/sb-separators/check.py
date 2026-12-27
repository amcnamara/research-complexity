"""Exact checks for the powered-cube counterexample. Run with python3 -B check.py."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod

ROWS = range(4)
SQUARE = (0, 1, 3, 2)
PAIRS = tuple(product(ROWS, repeat=2))
LEGAL = tuple((u ^ v).bit_count() <= 1 for u, v in PAIRS)
PARTITIONS = ((3, 12), (5, 10))  # row sets encoded by bit masks


@lru_cache(None)
def unions(columns):
    """Number of letters needed for each ordered pair, including equal rows."""
    return tuple(sum(bool(mask & ((1 << u) | (1 << v))) for mask in columns)
                 for u, v in PAIRS)


def fits(columns):
    return all(cost <= 3 for cost, legal in zip(unions(columns), LEGAL) if legal)


def coverage_test():
    # Use bias 2/3 to detect missing factors. One column has denominator 18.
    states = [(axis, sum(blocks), 2 ** size)
              for axis, split in enumerate(PARTITIONS)
              for size in range(3) for blocks in combinations(split, size)]
    experiments = []
    for sample in product(states, repeat=4):
        axes, masks, weights = zip(*sample)
        experiments.append((axes, masks, prod(weights)))
    den = 18 ** 4
    assert len(experiments) == 4096 and sum(w for _, _, w in experiments) == den
    # For two neighboring occurrences of one letter, coverage alone biases the axis.
    covered = [sum(w for axis, mask, w in states
                   if axis == a and mask & 3 == 3) for a in range(2)]
    assert Fraction(covered[0], sum(covered)) == Fraction(3, 5)
    closures = {(a, need): sum(block for block in split if block & need)
                for a, split in enumerate(PARTITIONS) for need in range(16)}
    minimum = Fraction(1)
    for x in product(ROWS, repeat=4):
        need = tuple(sum(1 << u for u in ROWS if x[u] == i) for i in ROWS)
        padded, axes, forced = Counter(), Counter(), Counter()
        for axis, mask, weight in experiments:
            required = tuple(closures[a, w] for a, w in zip(axis, need))
            forced[tuple(m | r for m, r in zip(mask, required))] += weight
            if any(w & ~m for w, m in zip(need, mask)):
                continue
            # Four places for dummy coins, of which only duplicates need success.
            duplicates = 4 - sum(r.bit_count() // 2 for r in required)
            mass = weight * 2 ** duplicates * 3 ** (4 - duplicates)
            padded[mask] += mass
            axes[axis] += mass
        # Padded law on actual masks equals the forced-mark experiment
        # times (2/3)^4. The common denominator is den * 3^4.
        assert len(axes) == 16 and set(axes.values()) == {den}
        assert padded == {m: 16 * w for m, w in forced.items()}
        assert sum(forced.values()) == den
        good = sum(w for m, w in forced.items() if fits(m))
        assert good > 0
        minimum = min(minimum, Fraction(good, den))
        if len(set(x)) == 4:
            # Each nonempty mask meets both diagonals. The union of the
            # two lists at either diagonal is full for a permutation word.
            for m in forced:
                assert all(n == 4 for n, ok in zip(unions(m), LEGAL) if not ok)
    assert minimum == Fraction(1, 648)
    print(f"256 words x {len(experiments)} box draws, minimum conditional "
          f"square mass at cap three = {minimum}, raw axis posterior = 3/5")


def square_protocol():
    # Four missing-letter boxes and two alternating rotations of each cyclic order.
    boxes = [tuple(15 if i != j else 0 for i in ROWS) for j in ROWS]
    for rest in permutations((1, 2, 3)):
        order = (0,) + rest
        for offset in (0, 2):
            masks = [0] * 4
            for j, v in enumerate(SQUARE):
                masks[order[(j + offset) % 4]] = (1 << v) | (1 << SQUARE[(j + 1) % 4])
            boxes.append(tuple(masks))
    assert len(set(boxes)) == 16 and all(fits(m) for m in boxes)
    agreements = tuple(t | ((t.bit_count() % 2) << 3) for t in range(8))
    tested = 0
    for x in product(ROWS, repeat=4):
        chosen = next(m for m in boxes if all(m[i] & (1 << u) for u, i in enumerate(x)))
        for (u, v), legal in zip(PAIRS, LEGAL):
            if not legal:
                continue
            required = sum(1 << i for i, mask in enumerate(chosen)
                           if mask & ((1 << u) | (1 << v)))
            for table in range(16):
                report = next(j for j, t in enumerate(agreements) if not (t ^ table) & required)
                decoded = agreements[report]
                assert all(((decoded ^ table) >> x[row]) & 1 == 0 for row in (u, v))
                tested += 1
    assert tested == 49152
    print(f"Square protocol with 16 cells and 8 reports checked on {tested} inputs")


def mean_test():
    # A nontrivial cap on edges of Hamming length one with mark bias 1/2.
    # Compute conditional means directly from both projected blocks.
    cases = 0
    n, k = 10, 4
    b = 1 << (n - k)
    for h in (1001, 1024):
        rows = range(h)
        words = (tuple(rows), (0,) * h, tuple(i % 23 for i in rows),
                 tuple(i >> 1 for i in rows), tuple((i * i) % h for i in rows))
        for u, v in ((0, 1), (1, 1), (h - 1, (h - 1) ^ 512)):
            total = [0] * len(words)
            cuts = 0
            for coords in combinations(range(n), k):
                bits = sum(1 << j for j in coords)
                labels = {u & bits, v & bits}
                split = len(labels) - 1
                cuts += split
                both = [i for i in rows if i & bits in labels]
                assert len(both) <= (1 + split) * b
                for j, x in enumerate(words):
                    forced = len({x[i] for i in both})
                    # Four times the mean. A free index costs 1/2 or 3/4.
                    total[j] += 4 * forced + (2 + split) * (h - forced)
            count = comb(n, k)
            assert cuts * n == count * k * (u != v)
            cap = Fraction(h, 2) + b + Fraction(h * cuts, count)
            assert cap < h
            for numerator in total:
                assert Fraction(numerator, 4 * count) <= cap
                cases += 1
    print(f"Conditional means within nontrivial caps in {cases} cases "
          f"over all {comb(n, k)} coordinate sets")


def variance_test():
    # Check the full-cube variance estimates for every nonempty A and radius.
    cases = 0
    for n in range(1, 5):
        h = 1 << n
        cube = range(h)
        distances = [[(u ^ v).bit_count() for v in cube] for u in cube]
        for mask in range(1, 1 << h):
            a = [i for i in cube if mask & (1 << i)]
            f = [min(row[i] for i in a) for row in distances]
            scaled = h * sum(d * d for d in f) - sum(f) ** 2  # h^2 times variance
            assert 4 * scaled <= h * h * n
            for r in range(n):
                far = sum(d > r for d in f)
                assert scaled >= len(a) * far * (r + 1) ** 2
            cases += 1
    print(f"Cube variance bounds for {cases} nonempty sets and all radii below dimension")


def star_test():
    for h in range(2, 11):
        edges = [(0, v) for v in range(1, h)]
        assert not [(u, v) for u, v in edges if 0 not in (u, v)]
        sizes = []
        for mask in range(1 << len(edges)):
            reached = {0}
            for j, (u, v) in enumerate(edges):
                if not mask & (1 << j):
                    reached.update((u, v))
            sizes.append((mask.bit_count(), len(reached)))
        for s in range(1, h + 1):
            assert min(cost for cost, largest in sizes if largest <= s) == h - s
    print("Star deletion counts for sizes 2 through 10")


if __name__ == "__main__":
    coverage_test()
    square_protocol()
    mean_test()
    variance_test()
    star_test()
