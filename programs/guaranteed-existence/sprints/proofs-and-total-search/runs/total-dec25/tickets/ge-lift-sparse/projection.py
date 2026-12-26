"""Exact finite projection and graph checks with separate small parameters."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ge-lift-allfields"))
from wires import Counts, audit, descent, graph, pyramid  # noqa: E402


def table(k, modulus):
    """Multiplication in a small polynomial basis, with all nonzero rows checked."""
    q = 1 << k
    rows = []
    for x in range(q):
        row = []
        for y in range(q):
            a, b, z = x, y, 0
            while b:
                if b & 1:
                    z ^= a
                a <<= 1
                if a & q:
                    a ^= modulus
                b >>= 1
            row.append(z)
        if x:
            assert sorted(row) == list(range(q))
        rows.append(row)
    return rows


def words(mul, coeffs, count):
    out = []
    for point in range(count):
        acc = 0
        for c in reversed(coeffs):
            acc = mul[point][acc] ^ c
        out.append(acc)
    return tuple(out)


def parity(x, y0, y1):
    return ((y0 & ~x) | (y1 & x)).bit_count() & 1


def fibers():
    # Degree < 2 over four elements at all four points. For each T through
    # size two, check the physical Gram array, including all address fibers.
    mul = table(2, 0b111)
    side = [words(mul, c, 4) for c in product(range(4), repeat=2)]
    pairs = list(product(side, repeat=2))
    decoded = [
        [sum(parity(x[i], y0[i], y1[i]) << i for i in range(4)) for y0, y1 in pairs]
        for x in side
    ]
    tested = 0
    for t in (1, 2):
        for T in combinations(range(4), t):
            mask = sum(1 << i for i in T)
            projection = [tuple(x[i] for i in T) for x in side]
            sizes = Counter(projection)
            assert len(sizes) == 4**t
            assert set(sizes.values()) == {4 ** (2 - t)}
            sign = [
                [1 - 2 * ((z & mask).bit_count() & 1) for z in row] for row in decoded
            ]
            assert all(sum(row) == 0 for row in sign)
            for i, row in enumerate(sign):
                for j, other in enumerate(sign):
                    dot = sum(a * b for a, b in zip(row, other, strict=True))
                    assert dot == len(pairs) * (projection[i] == projection[j])
                    tested += 1
            # Check exact reindexing, including the dependence of the
            # factors on the unused coefficients, for a signed product.
            u = [i % 5 - 2 for i in range(len(side))]
            v = [i % 7 - 3 for i in range(len(pairs))]
            raw = sum(
                u[i] * v[j] * z for i, row in enumerate(sign) for j, z in enumerate(row)
            )
            left, right = Counter(), Counter()
            for i, a in enumerate(projection):
                left[a] += u[i]
                for j, b in enumerate(projection):
                    right[a, b] += v[i * len(side) + j]
            projected = 0
            for x, f in left.items():
                for (y0, y1), g in right.items():
                    bit = sum(map(parity, x, y0, y1)) % 2
                    projected += f * g * (1 - 2 * bit)
            assert raw == projected
            assert (4**t) * raw**2 <= (6 * len(side) * len(pairs)) ** 2
    # Adverse example. The same one-sided words have fair independent
    # parity bits at every two points. Alice alone predicts any character.
    fake = [tuple(v.bit_count() & 1 for v in x) for x in side]
    for i, j in combinations(range(4), 2):
        assert set(Counter((x[i], x[j]) for x in fake).values()) == {4}
        pred = [(-1) ** (x[i] + x[j]) for x in fake]
        assert sum(
            u * ((-1) ** (x[i] + x[j])) for u, x in zip(pred, fake, strict=True)
        ) == len(side)
    return len(side), len(pairs), tested


def lines(count):
    # Each of 191 distinct affine lines has eight points. Each pair
    # intersects at most once. Thus every set of t <= 5 lines has at
    # least t(9-t) points occurring once, hence XOR weight at least 4t.
    masks = []
    for i in range(count):
        a, b = divmod(i, 17)
        assert a < 17
        mask = sum(1 << (17 * j + (a * j + b) % 17) for j in range(8))
        assert mask.bit_count() == 8
        assert all((mask & old).bit_count() <= 1 for old in masks)
        masks.append(mask)
    return masks


def run(mode):
    rng = Random(625)
    s = Counts(2, 2)
    dag = pyramid(2)
    size = len(s.forms) + len(dag)
    assert size == 191
    if mode == "evaluation":
        # Three coefficients per side word suffice for every local gate.
        mul = table(8, 0x11D)
        num = 3 * 3 * 8
    else:
        masks = lines(size)
        num = 3 * 8 * 17
    covered = set()
    patterns = set()
    example = None
    for trial in range(96):
        if mode == "evaluation":
            sides = [
                words(mul, [rng.getrandbits(8) for _ in range(3)], size)
                for _ in range(3)
            ]
            physical = list(map(parity, *sides))
        else:
            x, y0, y1 = [rng.getrandbits(8 * 17) for _ in range(3)]
            selected = (y0 & ~x) | (y1 & x)
            physical = [(selected & mask).bit_count() & 1 for mask in masks]
        bits = physical[: len(s.forms)] + [0, 1]
        valid = []
        tally = 0
        for layer, side, (u, e, v) in s.gates:
            patterns.add((side, bits[u], bits[e], bits[v]))
            err = bits[v] - bits[u] - bits[e]
            valid.append(err != 0)
            if layer < s.m:
                tally += (-1) ** side * (1 << layer) * err
        assert tally == 1
        blocks = descent(s.n, dag, physical[len(s.forms) :], valid)
        covered.update(idx for idx, good in enumerate(valid) if good)
        pp = graph(s, bits, valid, "parity")
        pd = graph(s, bits, valid, "directed")
        inj = graph(s, bits, valid, "injection")
        if trial == 0:
            example = audit(1, *inj, valid, blocks)
    assert covered == set(range(len(valid)))
    assert len(patterns) == 16
    return num, size, len(valid), len(patterns), pp, pd, example


if __name__ == "__main__":
    print("physical rows, columns, Gram entries", *fibers())
    for mode in ("evaluation", "lines"):
        print(
            "map, physical length, logical bits, labels, patterns, PPA, PPAD, SoML audit",
            mode,
            *run(mode),
        )
