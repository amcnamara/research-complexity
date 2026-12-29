"""Exhaustive finite tests for conditional pairing and adaptive histories."""
from collections import defaultdict
from itertools import combinations, product
from math import comb, prod


def signatures():
    # By permutation symmetry the old split is specified by one size.
    # The next mask has arbitrary Hamming weight within each class.
    cases = 0
    smallest = 1
    for j in (8, 16, 32):
        for x in range(j+1):
            y = j-x
            old = comb(x, 2) + comb(y, 2)
            assert 2*old >= 3*j
            for a in range(x+1):
                for b in range(y+1):
                    after = sum(comb(u, 2) for u in (a, x-a, b, y-b))
                    assert 3*after >= old
                    smallest = min(smallest, after/old)
                    cases += 1
    print("two-class splits", cases, "minimum fraction", smallest)


def reply(q, pair):
    a, b = pair
    return (q >> a ^ q >> b) & 1


def history_boxes():
    # Two rows, two distinct private sets per row. The indices in each
    # private set are local to that set. The second and third masks use
    # multiple coordinates of the earlier whole responses.
    pairs = tuple(combinations(range(6), 2))

    def masks(h):
        if not h:
            return 11, 21, 26, 35
        a = sum(b << j for j, b in enumerate(h[0]))
        c = sum(b << j for j, b in enumerate(h[-1]))
        return tuple((7*a + (3+j)*c + 11*j + len(h)) % 64 for j in range(4))

    counts = defaultdict(int)
    for world in product(pairs, repeat=4):
        h = ()
        for _ in range(3):
            h += (tuple(reply(q, p) for q, p in zip(masks(h), world, strict=True)),)
            counts[h] += 1
    for h, count in counts.items():
        sizes = []
        for i in range(4):
            sizes.append(sum(all(reply(masks(h[:a])[i], p) == row[i]
                                 for a, row in enumerate(h)) for p in pairs))
        assert all(sizes) and count == prod(sizes)
    assert sum(counts.values()) == 3*len(pairs)**4
    print("adaptive worlds", len(pairs)**4, "nonempty history boxes", len(counts))


def spare_masks():
    # The parents can repeat and may have arbitrary correlated values.
    # Each tap has its own spare. Count exactly the all-miss event.
    trials = 0
    for s, t in [(1, 3), (2, 2), (3, 2)]:
        size = 2*s*t
        for parent in range(1 << min(5, size)):
            word = sum(((parent >> (i % 5)) & 1) << i for i in range(size))
            count = sum(all(((word ^ spare) >> i & 1) == 0 for i in range(size))
                        for spare in range(1 << size))
            assert count == 1
            trials += 1
    print("conditional spare tables", trials)


def tape_count():
    # Enumerate all fair success sequences in aggregated form.
    for length in range(1, 221):
        counts = [comb(length, i) for i in range(length+1)]
        assert sum(c << (length-i) for i, c in enumerate(counts)) == 3**length
        for n in range(1, length//36+1):
            fails = sum(counts[:3*n])
            assert fails**4 <= 2**(3*length)
    print("geometric tails through 220 trials")


if __name__ == "__main__":
    signatures()
    history_boxes()
    spare_masks()
    tape_count()
