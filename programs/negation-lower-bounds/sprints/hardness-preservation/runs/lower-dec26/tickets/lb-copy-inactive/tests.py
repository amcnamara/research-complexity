"""Order comparisons for the stronger selection statements, on fixed small tables."""

from itertools import permutations, product


def latent():
    # The two roots 0, 3 lead to the two sites. A turn back to the
    # first root represents the private path, with interiors contracted.
    pins = {(0, 1), (1, 1), (2, 2), (2, 0), (3, 4), (4, 4), (5, 5), (5, 3)}
    settings = [set(), {(3, 3), (0, 4), (5, 0)}, {(0, 0), (3, 3)}]
    inputs = [(1, 2), (4, 5)]
    terms = [set(enumerate(order)) for order in permutations(range(6))]
    for a, b in product(range(2), repeat=2):
        on = {arc for arc, bit in zip(inputs, (a, b), strict=True) if bit}
        words = [pins | extra | on for extra in settings]
        assert words[0] <= words[1] and words[0] <= words[2]
        assert [any(term <= w for term in terms) for w in words] == [a and b, a or b, True]
    print("latent and raised site words", len(settings) * 4)


def yes(x):
    return (x & 9) == 9 or (x & 6) == 6


def bridge(x):
    return yes(x & 15) or bool(x & 15 and x & 48)


def lower(x, y):
    return all((a | b) == b for a, b in zip(x, y, strict=True))


def exchange():
    # One four-bit smaller graph per variable factor. Bits 16 and 32
    # mark the two repair sites. Bit 64 is an irrelevant site.
    zset = [x for x in range(16) if not yes(x) and
            all(yes(x | b) for b in (1, 2, 4, 8) if not x & b)]
    assert zset == [3, 5, 10, 12]
    labels = len(zset)
    dummies = set(range(labels))
    variable = [labels, labels + 1]
    codes = {}
    for j in variable:
        for d, z in enumerate(zset):
            system = frozenset((dummies - {d}) | {j})
            assert system not in codes and len(system) == labels
            codes[system] = (j, z)
    # Loops are held fixed on a common dummy. A removed dummy rises to top.
    witness = 3 | 112
    bad = good = 0
    for x, y in product(range(16), repeat=2):
        pin = [witness] * labels + [x | 64, y | 64]
        if yes(x) and yes(y):
            lo = [3 | 16] * labels + pin[labels:]
            assert lower(lo, pin) and all(map(bridge, lo))
            good += 1
        else:
            for j in variable:
                a = pin[j] & 15
                if yes(a):
                    continue
                found = False
                for d, z in enumerate(zset):
                    if a | z != z:
                        continue
                    system = frozenset((dummies - {d}) | {j})
                    assert codes[system] == (j, z)
                    hi = [witness if i in system else 127 for i in range(len(pin))]
                    hi[j] = z | 64
                    assert lower(pin, hi)
                    assert [i for i, word in enumerate(hi) if not bridge(word)] == [j]
                    found = True
                    bad += 1
                assert found
    print("distinct negative systems, lower tests, upper comparisons", len(codes), good, bad)


def fixed():
    # Extra independent dummy component. Bit 4 bypasses it.
    def component(x, u):
        return bridge(x) and bool(u & 7)

    good = bad = 0
    for v in product(range(16), repeat=2):
        pin = [x | 64 for x in v] + [3, 3]
        if all(map(yes, v)):
            lo = [*v, 1, 1]
            assert lower(lo, pin)
            assert all(component(lo[i], lo[2 + i]) for i in range(2))
            good += 1
        else:
            for j, x in enumerate(v):
                if yes(x):
                    continue
                hi = [127, 127, 7, 3]
                hi[j] = 64 | next(z for z in (3, 5, 10, 12) if (x | z) == z)
                assert lower(pin, hi)
                assert [i for i in range(2) if not component(hi[i], hi[2 + i])] == [j]
                assert all(component(hi[j] | bit, hi[2 + j]) for bit in (16, 32))
                bad += 1
    print("fixed-set lower comparisons, upper comparisons", good, bad)


def boundaries():
    for k in range(1, 5):
        # A positive point can choose either bit of each pair. A maximal
        # negative fails just one block, with one bit missing at every point.
        pairs = [3 << (2 * j) for j in range(k)]
        top = (1 << (2 * k)) - 1
        minimal = {x for x in range(top + 1)
                   if all(x & p for p in pairs) and x.bit_count() == k}
        assert len(minimal) == 2**k
        def product_yes(w):
            return all(any(x & p == p for p in pairs) for x in w)

        false_max = {w for w in product(range(top + 1), repeat=2)
                     if not product_yes(w)
                     and all(product_yes(tuple(x | (bit if j == i else 0)
                                               for j, x in enumerate(w)))
                             for i in range(2) for bit in (1 << r for r in range(2 * k))
                             if not w[i] & bit)}
        assert false_max == {(x, top) for x in minimal} | {(top, x) for x in minimal}
        assert len(false_max) == 2 * 2**k
    print("one-copy minimal positives and two-copy maximal negatives", len(minimal), len(false_max))


def clauses():
    # Test each subfamily of the four local controls for (21).
    # The downset of a local negative is exactly the false set of its clause.
    total = 0
    for chosen in range(16):
        codes = [z for i, z in enumerate((3, 5, 10, 12)) if chosen & (1 << i)]
        for x in range(128):
            # Low sites exactly when x & 48 == 0.
            result = all(bool(x & (15 ^ z)) or bool(x & 48) for z in codes)
            down = any((x | (z | 64)) == (z | 64) for z in codes)
            assert result != down
            assert not bridge(x) or result
            if x & 15 in codes:
                assert result == bool(x & 48)
            total += 1
    print("local clause cases", total)


if __name__ == "__main__":
    latent()
    exchange()
    fixed()
    boundaries()
    clauses()
