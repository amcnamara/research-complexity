"""Exact small counts for the error floor and the controls. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod


def distinct_probability(q, count):
    return prod(F(q - i, q) for i in range(count))


def prefix_rates():
    for w in range(2, 11):
        m = 1 << w
        q = m*m
        count = 4*m//5
        p = distinct_probability(q, m)
        u = distinct_probability(q//2, count)
        a = u / distinct_probability(q, count)
        b = (u - p*a) / (1 - p)
        if w == 2:
            def accept(x):
                return len({a // 2 for a in x[:count]}) == count
            good = [x for x in product(range(q), repeat=m) if accept(x)]
            distinct = sum(len(set(x)) == m for x in good)
            assert u == F(len(good), q**m)
            assert a == distinct / (p * q**m)
            assert b == (len(good)-distinct) / ((1-p) * q**m)
            assert b > F(1, 3)  # the limiting statement needs a size qualification
        else:
            assert max(1-a, b) < F(1, 3)
        for r in range(w, 2*w+1):
            t = 1 << (2*w-r)
            rounds = (16*t).bit_length()
            sizes = [16*(j+1)**2 * ((16*t) >> j) for j in range(rounds)]
            assert 2 * sum(sizes) <= 6144*t
            assert F(1, 16) + sum(F(1, 16*i*i) for i in range(1, rounds+1)) <= F(3, 16)
    # A finite counting check. Count all binary truth tables for each gate,
    # arbitrary predecessors among inputs, constants and wires, and an output.
    w, d = 256, 24
    s = (2*w+d)**2
    address = (d+s+1).bit_length()
    desc = s.bit_length() + address + s * (4 + 2*address)
    assert 2**d == w**3 and desc < 2**d
    print(f"w=2..10: rates and schedules; mask at w=256: {desc} < {2**d} bits")


def linear_images():
    """Enumerate ordered bases of the four-bit space."""
    vectors = range(1, 16)
    counts = [Counter() for _ in range(16)]
    bases = 0
    for columns in permutations(vectors, 4):
        images = [0]
        for col in columns:
            if col in images:
                break
            images += [x ^ col for x in images]
        else:
            bases += 1
            for x in vectors:
                counts[x][images[x]] += 1
    assert bases == 20160
    for x in vectors:
        assert counts[x] == Counter({v: bases//15 for v in vectors})
        for r in range(2, 5):
            t = 1 << (4-r)
            for keep in [lambda v: v // t, lambda v: v % (1 << r)]:
                assert sum(counts[x][v] for v in vectors if not keep(v)) == bases*(t-1)//15

    m = 4
    mix = F(2*(m+1), 3*m+2)
    limit = F(m, 3*m+2)
    # A projected collision occurs iff the single hidden direction is
    # realized by at least one pair. All repetitions fail the test.
    errors = [mix * F(len({x ^ y for x, y in combinations(words, 2)}), 15)
              for words in combinations(range(16), m)]
    assert max(errors) == limit == 1-mix < F(1, 3)
    print(f"{bases} linear maps; {len(errors)} distinct sets; worst mixed error {limit}")


def bucket_step():
    """Check intersections and the conditional first moment for one fresh round."""
    items = range(4)
    family = [{i for i in items if mask >> i & 1} for mask in range(16)]
    cases = 0
    for buckets in (2, 3, 4):
        for left, right in product(family, repeat=2):
            total = 0
            for labels in product(range(buckets), repeat=4):
                both = {labels[i] for i in left} & {labels[i] for i in right}
                active = {i for i in items if labels[i] in both}
                assert left & right <= active
                size = len(active & left) + len(active & right)
                assert bool(active) == bool(size)
                total += size
                cases += 1
            if left.isdisjoint(right):
                assert F(total, buckets**4) <= F(2*len(left)*len(right), buckets)
    print(f"{cases} bucket assignments with ordered set pairs")


def cubes(pivot):
    """Four words of four bits. Optionally solve a pivot bit by a global parity."""
    m = 4
    q = 16
    free = m - int(pivot)
    yes, no = Counter(), Counter()
    count = 0
    for high in (range(0, q, 2) if pivot else [None]):
        forbidden = {high, high+1} if pivot else set()
        for i, j in combinations(range(free), 2):
            for u, v in product(range(m), repeat=2):
                row = set(range(m*u, m*u+m))
                col = set(range(v, q, m))
                if (row | col) & forbidden:
                    continue
                outside = set(range(q)) - forbidden - row - col
                for rest in permutations(outside, free-2):
                    count += 1
                    points = []
                    for x, y in product(row, col):
                        park = iter(rest)
                        z = tuple(x if l == i else y if l == j else next(park)
                                  for l in range(free))
                        if pivot:
                            z += (high + (sum(a.bit_count() for a in z) % 2),)
                        points.append(z)
                        (no if x == y else yes)[z] += 1
                        assert (len(set(z)) == m) == (x != y)
                    assert len(set(points)) == q
                    for r in range(1, 4):
                        # The projected equality bit disagrees with the
                        # all-zero image at the unique full collision.
                        assert sum(a[i] >> (4-r) == a[j] >> (4-r)
                                   for a in points) == 2**(4-r)
    assert count > 0 and max(no.values()) == 1
    assert max(yes.values()) <= comb(free, 2)
    print(f"pivot={pivot}: {count} cubes, max no/yes multiplicities 1/{max(yes.values())}")


if __name__ == "__main__":
    prefix_rates()
    linear_images()
    bucket_step()
    cubes(False)
    cubes(True)
