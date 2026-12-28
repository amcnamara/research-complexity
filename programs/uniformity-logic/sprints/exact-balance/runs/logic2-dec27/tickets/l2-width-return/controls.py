"""Exact finite controls for the ordered packet and nesting arguments.

These use small slabs and simulated streams. They do not compile a square,
test a system of local laws, or estimate the constant in the level bound.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, floor


def deck(word, size):
    return Counter(combinations(word, size))


def slab_letter(i):
    """(digit, left carry, right carry) for each of four successive rows."""
    a = Fraction(1)
    answer = []
    for _ in range(4):
        p, q = (2, 1) if a <= 3 else (1, 3)
        b = p * a / q

        def carry(j):
            return p * floor(j * a) - q * floor(j * b)

        digit = floor((i + 1) * a) - floor(i * a)
        assert 1 <= digit <= 6
        answer.append((digit, carry(i), carry(i + 1)))
        a = b
    return tuple(answer)


def slab(bits, width, radius, alphabet):
    # A small instance with a repeated period-three geometric overlay.
    # The outside positions have individual colours, even at the cut.
    pad = 5
    letters = []
    length = width * len(bits) + 2 * pad
    for x in range(length):
        group, offset = divmod(x - pad, width)
        inside = 0 <= group < len(bits)
        payload = bits[group] if inside and offset == 15 else 0
        geometry = slab_letter(x)
        assert geometry == slab_letter(x + 3)
        letters.append((geometry, payload, None if inside else x))
    out = []
    for x in range(length):
        window = tuple(letters[y % length] for y in range(x - radius, x + radius + 1))
        out.append(alphabet.setdefault(window, len(alphabet)))
    return out


def gap_histogram(labels, size, radius):
    # Sorted distinct anchors suffice, since repetitions and permutations
    # are fixed operations on the answers. Faster explicit loop for triples.
    height = 2 * radius + 1
    capped = [min(t, height) for t in range(len(labels))]
    if size == 3:
        return Counter((labels[x], labels[y], labels[z], capped[y - x], capped[z - y])
                       for x, y, z in combinations(range(len(labels)), size))
    return Counter(tuple(labels[x] for x in sites) +
                   tuple(capped[y - x] for x, y in zip(sites, sites[1:]))
                   for sites in combinations(range(len(labels)), size))


def ordered_packets():
    # The two depth-three words suffice to test overlap and first disagreement.
    u, v = (0,), (1,)
    for _ in range(3):
        u, v = u + v, v + u
    assert u[0] != v[0]
    assert all(deck(u, h) == deck(v, h) for h in range(4))
    assert deck(u, 4) != deck(v, 4)
    alphabet = {}
    left, right = [slab(word, 33, 1, alphabet) for word in (u, v)]
    assert len(left) == len(right)
    count = types = 0
    for h in range(1, 4):
        hist = gap_histogram(left, h, 1)
        assert hist == gap_histogram(right, h, 1)
        assert sum(hist.values()) == comb(len(left), h)
        count += sum(hist.values())
        types += len(hist)
    # Losing divisibility by the period breaks equality at a single query.
    phase_a, phase_b = [slab(word, 34, 1, alphabet) for word in (u, v)]
    assert Counter(phase_a) != Counter(phase_b)
    print(f"ordered patches {len(left)} columns, {count} tuples per side, {types} types")


def gap_controls():
    # Each group starts at a surviving anchor. Its offsets encode tests that
    # were moved to that anchor by earlier merges. Return the whole histogram.
    word = "001020120311020"
    total = len(word)
    radius = 2
    colours = [tuple(word[t % total] for t in range(i - 1, i + 2)) for i in range(total)]

    def direct(groups, thresholds):
        result = Counter()
        for sites in combinations(range(total), len(groups)):
            if any(x + h >= y for x, h, y in zip(sites, thresholds, sites[1:])):
                continue
            if any(site + max(g) >= total for site, g in zip(sites, groups)):
                continue
            labels = tuple(colours[site + j] for site, g in zip(sites, groups) for j in g)
            result[labels] += 1
        return result

    def recursive(groups, thresholds):
        result = direct(groups, ())
        for i, h in enumerate(thresholds):
            for delta in range(1, h + 1):
                merged = groups[i] + tuple(delta + j for j in groups[i + 1])
                reduced = groups[:i] + (merged,) + groups[i + 2:]
                bounds = thresholds[:i] + ((delta,) if i + 2 < len(groups) else ())
                result.subtract(recursive(reduced, bounds))
        assert min(result.values(), default=0) >= 0
        return +result

    checked = 0
    for h in range(1, 5):
        groups = ((0,),) * h
        for thresholds in product(range(2 * radius + 1), repeat=h - 1):
            assert direct(groups, thresholds) == recursive(groups, thresholds)
            checked += 1
    print(f"first failed gap {checked} threshold lists")


def factor(keys, p, x, y):
    if y <= x or keys[y] - keys[x] > 6 * p:
        return 0
    assert y - x <= 6
    return sum((-1) ** h for h in range(6) for _ in combinations(range(x + 1, y), h))


def windows():
    r = 3
    labels = [((group >> j) & 1, int(j == 0)) for group in range(2 ** r) for j in range(r)]
    n = len(labels)
    words = [tuple(labels[g:g + r]) for g in range(0, n, r)]
    payload = [(j * (j + 7) // 2) % 2 for j in range(n)]
    p = 3
    shifts = 0
    for steps in ((1,), (6,), (1, 4, 2, 6, 5, 3), (1, 1, 3, 1)):
        keys = [0]
        for i in range(n):
            keys.append(keys[-1] + sum(steps[t % len(steps)] for t in range(i * p, (i + 1) * p)))
        adj = [[factor(keys, p, x, y) for y in range(n + 1)] for x in range(n + 1)]
        assert all(adj[x][y] == int(y == x + 1) for x, y in product(range(n + 1), repeat=2))
        # Prefix totals at *every* mark, using the signed expression for each
        # link and testing the boundary recurrence with a changing last slot.
        for word, offset in product(words, range(r)):
            previous = 0
            for mark in range(n + 1):
                value = boundary = 0
                for x, y, z in combinations(range(mark), r):
                    if (labels[x], labels[y], labels[z]) != word:
                        continue
                    f = adj[x][y] * adj[y][z] * payload[(x, y, z)[offset]]
                    value += f
                    boundary += f * adj[z][mark]
                assert value == previous + boundary
                previous = value
                shifts += 1
            i = words.index(word) * r + offset
            assert previous == payload[i]
    print(f"label windows {shifts} prefix totals, {n} payloads in each of four geometries")


def holds():
    # Leave both words in ordinary order and reverse the visit order only.
    # A visiting record is (slot, read, write, outward).
    counts = [0, 0]
    for a in product((0, 1), repeat=4):
        for b in product((0, 1), repeat=4):
            visits = []
            for i, bit in enumerate(a):
                visits.extend([(i, None, bit, True)] + [(i, bit, bit, True)] * (1 + i % 3))
            visits.append((len(a), None, None, False))
            for i in reversed(range(len(b))):
                visits.extend([(i, b[i], b[i], False)] * (2 + i % 2))
            last = {}
            pairs = []
            errors = []
            for t, (i, read, write, outward) in enumerate(visits):
                if i in last:
                    j = last[i]
                    other = visits[j]
                    if other[-1] != outward:
                        pairs.append((j, t))
                        if read != other[2]:
                            errors.append(i)
                    else:
                        assert read == other[2]
                last[i] = t
            assert len(pairs) == len(a)
            assert all(j < i < k < l for (i, k), (j, l) in combinations(pairs, 2))
            assert sorted(errors) == [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
            counts[bool(errors)] += 1
    print(f"held reads {counts[0]} consistent and {counts[1]} disputed pairs of streams")


def contrasts():
    """Test the two decoupled controls in blocks.md with no floating point."""
    cases = [0, 0, 0]
    for p in range(2, 11):
        h = p // 2
        for prefix in product((0, 1), repeat=p):
            for bit in (0, 1):
                word = prefix + (bit,)
                if all(word[:-d] != word[d:] for d in range(1, h + 1)):
                    break
            else:
                raise AssertionError("both extensions have short periods")
            for suffix in product((0, 1), repeat=h):
                same = word + suffix
                other = prefix + (1 - bit,) + suffix
                assert all(same[d:d+p+1] != word for d in range(1, h + 1))
                hits = [d for d in range(1, h + 1) if other[d:d+p+1] == word]
                assert len(hits) <= 1
                cases[0 if not hits else min(2, hits[0])] += 1
    assert all(cases)
    print(f"other extension (no hit, unit shift, later shift) {tuple(cases)}")

    tested = 0
    for n in range(2, 41):
        b = (4 * n - 1).bit_length()
        for h in range(1, n // 2 + 1):
            r = 1
            while r * r * h < 4 * n:
                r += 1
            total = Fraction(0)
            for t in range(h + 1, n + 1):
                z = 1 - Fraction(2 * t, n)
                k0, k1 = 0, 1
                for _ in range(1, r):
                    k0, k1 = k1, 2 + 2 * z * k1 - k0
                power = (Fraction(k1, r * r) ** 2) ** b
                assert power <= Fraction(1, 16 ** b)
                # Covers every possible nearby zero including t=1.
                total += n * power
            assert total < 1
            tested += 1
    print(f"powered separator {tested} exact tail bounds")


if __name__ == "__main__":
    ordered_packets()
    gap_controls()
    windows()
    holds()
    contrasts()
