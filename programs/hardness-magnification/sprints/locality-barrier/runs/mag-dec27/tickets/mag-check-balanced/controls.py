"""Finite controls for the balanced two-bit statement. Run with assertions on."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


def span(values):
    result = {0}
    for value in values:
        result |= {point ^ value for point in result}
    return result


def check_pairs():
    # A suffix permutation preserving the literal leaves only two histograms.
    halves = list(combinations_with_replacement(range(4), 8))
    counts = Counter()
    for left, right in product(halves, repeat=2):
        colors = left + right
        image = span(set(colors[0] ^ c for c in colors))
        rank = len(image).bit_length() - 1
        counts[rank] += 1
        a, b = (max(range(4), key=side.count) for side in (left, right))
        assert left.count(a) >= 2 and right.count(b) >= 2
        offers = {}
        for i, x in enumerate(left):
            for j, y in enumerate(right):
                if x == a or y == b:
                    offers.setdefault(x ^ y, (i, j))
        assert span(offers) == image
        basis = sorted(set(offers) - {0})[:rank]
        used_left, used_right = set(), set()
        for effect in basis:
            i, j = offers[effect]
            if i in used_left:
                assert left[i] == a
                i = next(t for t in range(8) if left[t] == a and t not in used_left)
            if j in used_right:
                assert right[j] == b
                j = next(t for t in range(8) if right[t] == b and t not in used_right)
            assert (left[i] ^ right[j]) == effect
            used_left.add(i)
            used_right.add(j)
        assert len(used_left) == len(used_right) == rank and span(basis) == image

        # Also check the single-anchor construction with compensating flips.
        anchor = max(range(4), key=colors.count)
        anchors = [i for i, c in enumerate(colors) if c == anchor]
        effects = sorted({c ^ anchor for c in colors} - {0})[:rank]
        pairs = [(colors.index(x ^ anchor), anchors[j]) for j, x in enumerate(effects)]
        endpoints = {i for pair in pairs for i in pair}
        assert len(endpoints) == 2 * rank
        c = sum(i >= 8 for i in endpoints)
        spare = [i for i in range(16) if i not in endpoints and (i >= 8) == (c < rank)]
        assert len(spare) >= abs(c - rank)
        base = set(range(8, 16)) ^ set(spare[:abs(c - rank)])
        outputs = set()
        for choice in product((0, 1), repeat=rank):
            ones = (base - endpoints) | {pair[t] for pair, t in zip(pairs, choice)}
            assert len(ones) == 8
            z = 0
            for i in ones:
                z ^= colors[i]
            outputs.add(z)
        assert outputs == {next(iter(outputs)) ^ x for x in image}
    assert sum(counts.values()) == 27225
    # Outside the large-half hypothesis, all three perfect matchings fail.
    assert span(range(4)) == set(range(4))
    assert all((i ^ j) == (s ^ t) for i, j, s, t in permutations(range(4)))
    print("B=16 paired histograms by rank", sorted(counts.items()))


def swap(v, label):
    for j in range(2):
        if (label >> j) & 1 and ((v >> j) ^ (v >> (j + 4))) & 1:
            v ^= (1 << j) | (1 << (j + 4))
    return v


def walk_control(q, mask):
    # p has four zeros and four ones. The two swaps act on bits 0,4 and 1,5.
    p, labels = 15, range(4)
    family = [swap(p, i) for i in labels]
    pivots = sorted({swap(q, i) for i in labels})
    assert len(set(family)) == 4 and set(family).isdisjoint(pivots)
    assert all(swap(swap(v, i), i) == v for v in range(256) for i in labels)
    assert all(swap(family[j], i) == family[i ^ j] for i, j in product(labels, repeat=2))
    states = range(1 << (4 + 2 * len(pivots)))
    tests = []
    for x in states:
        # The patterns differ by one exchange (suffixes 0,8).
        table = {v: 0xff00 ^ (0x101 * ((x >> i) & 1)) for i, v in enumerate(family)}
        for j, v in enumerate(pivots):
            table[v] = 0xff00 ^ (0x101 * ((x >> (4 + 2 * j)) & 3))
        assert all(block.bit_count() == 8 for block in table.values())
        # All omitted blocks are the suffix literal, of even weight too.
        def test(i, complement):
            def word(v):
                return table[swap(v, i)] ^ complement

            # A repeated coefficient on an entire block vanishes by parity.
            parity = 3 * (word(q).bit_count() % 2)
            first = (word(family[1]) & 1) ^ (word(q) & 1)
            second = ((word(family[2]) & 1) << 1) ^ (word(q) & 2)
            return 3 ^ parity ^ ((first ^ second) & mask)

        result = tuple(test(i, 0) for i in labels)
        assert result == tuple(test(i, 0xffff) for i in labels)
        tests.append(result)
    target = 3
    for i in labels:
        histogram = Counter(row[i] for row in tests)
        assert set(histogram) == {target ^ (mask & v) for v in labels}
        assert set(histogram.values()) == {len(states) // len(histogram)}
        assert all(tests[x][i] == tests[x ^ (1 << i)][i] for x in states)
    false_pass = false_fail = examined = 0
    for length in range(1, 5):
        for order in permutations(labels, length):
            offset = 0
            translated = []
            for i in order:
                translated.append((i, target ^ tests[0][i] ^ tests[offset][i]))
                offset ^= 1 << i
            for start in states:
                current = start
                for i in order:
                    if tests[current][i] != target:
                        break
                    current ^= 1 << i
                legal = current == (start ^ offset)  # distinct labels
                fixed = all(tests[start][i] == rhs for i, rhs in translated)
                stale = all(tests[start][i] == target for i in order)
                assert legal == fixed
                false_pass += stale and not legal
                false_fail += legal and not stale
                examined += 1
    assert bool(false_pass) == bool(false_fail) == bool(mask)
    return examined, false_pass, false_fail


def check_walks():
    # One neighbor of p, then a common pivot prefix fixed by both swaps.
    cases = [walk_control(q, mask) for q in (15 ^ 128, 15 ^ 128 ^ 3) for mask in (0, 1, 3)]
    print("start/list cases, stale false passes, stale false failures", *map(sum, zip(*cases)))


def check_monomials():
    # Two-bit addresses. Test every rank-two coefficient array and every
    # two-slot map separating its first independent pair of columns.
    full = total = cancellations = 0
    for colors in product(range(4), repeat=4):
        bases = [(i, j) for i, j in combinations(range(4), 2)
                 if colors[i] and colors[j] and colors[i] != colors[j]]
        if not bases:
            continue
        full += 1
        a, b = bases[0]
        for slots in product(range(2), repeat=4):
            if slots[a] == slots[b]:
                continue
            total += 1
            def monomial(i, j):
                return ((i & 1) + (j & 1), (i >> 1) + (j >> 1))

            odd = set()
            for i, j in bases:
                if slots[i] != slots[j]:
                    odd ^= {monomial(i, j)}
            assert monomial(a, b) in odd
            cancellations += len(odd) % 2 == 0  # setting both variables to one
    assert full == 210 and total == 1680 and cancellations > 0
    print("full rank arrays, separating maps counted per array, unweighted cancellations",
          full, total, cancellations)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check_pairs()
    check_walks()
    check_monomials()
