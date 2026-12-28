"""Finite controls for the small-shore test. Standard Python, no data files."""
from collections import Counter
from itertools import combinations
from math import comb


def parity(x):
    return x.bit_count() & 1


def sign(x):
    return 1 - 2*parity(x)


def cut_table(n, edges):
    return [sum(1 << i for i, (u, v) in enumerate(edges)
                if ((a >> u) ^ (a >> v)) & 1) for a in range(1 << n)]


def test(name, n, edges, masks, exhaustive=False):
    # Each listed deletion is equally likely. Offsets and addresses are uniform.
    cuts = cut_table(n, edges)
    k = (n-1)//2
    small = [a for a in range(1 << n) if a.bit_count() <= k]
    assert all(len({cuts[a] & ~d for a in small}) == len(small)
               for d in masks)
    stars = [cuts[1 << i] for i in range(n)]
    mx = 0
    for i in range(n):
        mid = [a for a in small if a.bit_count() == k and not a & (1 << i)]
        assert len(mid) == comb(n-1, k)
        count = Counter(cuts[a] & ~d for a in mid for d in masks)
        assert 0 not in count
        for f, multiplicity in count.items():
            assert multiplicity <= sum(not f & d for d in masks)
        mx = max(mx, max(count.values()))
    assert mx < len(masks)

    # z ranges over every possible vector of addressed bits. Check cancellation
    # pointwise for every odd charge and every eligible answer.
    pairs = 0
    for charge in range(1 << n):
        if not parity(charge):
            continue
        for z in range(1 << len(edges)):
            bad = charge ^ sum(parity(star & z) << i
                               for i, star in enumerate(stars))
            assert parity(bad)
            values = {a: sign(a & charge)*sign(cuts[a] & z) for a in small}
            total = sum(values.values())
            for i in range(n):
                if bad & (1 << i):
                    assert total == sum(v for a, v in values.items()
                                        if a.bit_count() == k and not a & (1 << i))
                    pairs += 1

    if exhaustive:
        # Compute the whole second moment without assuming orthogonality.
        size = 1 << len(edges)
        mid = [a for a in small if a.bit_count() == k and not a & 1]
        gram = Counter()
        for d in masks:
            for t in range(size):
                column = [sum(sign(a & 2)*sign(cuts[a] & (t ^ (x & ~d)))
                              for a in mid) for x in range(size)]
                coeff = [sum(c*sign(f & x) for x, c in enumerate(column))
                         for f in range(size)]
                for f, cf in enumerate(coeff):
                    if cf:
                        for g, cg in enumerate(coeff):
                            if cg:
                                gram[f, g] += cf*cg
        expected = Counter(cuts[a] & ~d for a in mid for d in masks)
        for f in range(size):
            for g in range(size):
                assert gram[f, g] == (size**3*expected[f] if f == g else 0)
    print(name, "pointwise checks", pairs, "max squared norm", mx, "/", len(masks))


def main():
    for n in (4, 5):
        edges = list(combinations(range(n), 2))
        test(f"K{n}", n, edges, [1 << j for j in range(len(edges))], n == 4)
    cycle = [(j, (j+1) % 6) for j in range(6)]
    test("cycle6", 6, cycle, [1 << j for j in range(6)])
    # Removing two edges can disconnect the graph. Even among the middle
    # shores avoiding the answer 0, the frequencies can then collide.
    cuts = cut_table(6, cycle)
    mid = [a for a in range(64) if a.bit_count() == 2 and not a & 1]
    bad_masks = [d for d in range(64) if d.bit_count() == 2
                 and len({cuts[a] & ~d for a in mid}) < len(mid)]
    assert bad_masks
    print("cycle6 double deletions causing a collision", len(bad_masks))


if __name__ == "__main__":
    main()
