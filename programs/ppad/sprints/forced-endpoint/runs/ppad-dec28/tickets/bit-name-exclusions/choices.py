"""Finite checks of selector independence and truth-prefix uniqueness."""
from itertools import combinations, product
from collections import Counter
from catalog import modulus, mul, rem


def conditional():
    q = 8
    f = modulus(3)
    joint = Counter()
    sums = Counter()
    for a, b, c in product(range(q), repeat=3):
        def at(x):
            return a ^ mul(x, b ^ mul(x, c, f), f)

        first = at(1)
        # The two subsequent fields are selected after fixing the first one.
        i = 2+(first % 3)
        j = 5+(first // 3)
        joint[first, at(i), at(j)] += 1
        # Nonuniform single-field exclusion lists, dependent on the first value.
        targets = [set(range((first+x) % 5)) for x in range(2, 8)]
        y = sum(at(x) in targets[x-2] for x in range(2, 8))
        sums[first, y] += 1
    assert len(joint) == q**3 and set(joint.values()) == {1}
    for a in range(q):
        sizes = [(a+x) % 5 for x in range(2, 8)]
        s1 = sum(count*y for (v, y), count in sums.items() if v == a)
        s2 = sum(count*y*y for (v, y), count in sums.items() if v == a)
        assert s1 == q*sum(sizes)
        assert s2 == s1 + 2*sum(x*y for x, y in combinations(sizes, 2))
    print("conditional selector triples, first and second moment pairs", len(joint), q)


def prefix():
    t = 5
    q = 1 << t
    outer = 7
    irreducibles = [f for f in range(q, 2*q)
                    if all(rem(f, d) for d in range(2, 2 << (t//2)))]
    all_prefixes = set()
    for f in irreducibles:
        powers = [1]
        for _ in range(2*t+outer-1):
            powers.append(rem(powers[-1] << 1, f))
        for y in range(1, q):
            word = sum(((v & y).bit_count() % 2) << i for i, v in enumerate(powers))
            for seed in range(1 << outer):
                all_prefixes.add(word ^ (seed << (2*t)))
    assert len(all_prefixes) == len(irreducibles)*(q-1)*(1 << outer)
    print("truth prefixes across all outer and nonzero inner seeds", len(all_prefixes))


def toggles():
    # Arbitrary permitted subsets larger than half the low-bit space.
    # Exclude two other names for distinctness *after* reserving the pair.
    checks = 0
    for size in range(5, 9):
        for entries in combinations(range(8), size):
            for j in range(3):
                x = next(i for i in entries if (i ^ (1 << j)) in entries)
                reserved = {x, x ^ (1 << j)}
                assert len(set(entries)-reserved) >= 2
                checks += 1
    print("bit toggles on dense allowed subsets", checks)


if __name__ == "__main__":
    conditional()
    prefix()
    toggles()
