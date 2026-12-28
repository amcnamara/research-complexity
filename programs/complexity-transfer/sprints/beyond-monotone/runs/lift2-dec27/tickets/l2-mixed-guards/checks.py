"""Exact finite stress tests for the separate parts of the mixed projection."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, prod


def balance():
    # Two stages of triples. Check conditional balance, and see why
    # unconditional uniformity on the final whole group cannot be used.
    law = tuple(permutations((0, 1, 2)))  # 2 is a star
    seen = Counter()
    for a, b, c, last in product(law, repeat=4):
        end = tuple(v if v != 2 else z for block, z in zip((a, b, c), last)
                    for v in block)
        assert end.count(2) == 1 and end.count(0) == end.count(1) == 4
        for x in (0, 1):
            assert (sum(x if v == 2 else v for v in end) > 4) == bool(x)
        seen[end] += 1
    assert len(seen) == 324 and set(seen.values()) == {4}
    assert all(sum(m for rho, m in seen.items() if rho[i] == 2) * 9
               == 6 ** 4 for i in range(9))
    print("balanced histories, support, all final words", sum(seen.values()),
          len(seen), 9 * comb(8, 4))


def extend(space, v):
    return space | frozenset(x ^ v for x in space)


def rank_counts(B, r):
    # Count all column choices conditional on the distinguished survivor.
    # Columns on fixed zeros are irrelevant. Aggregate equal partial spans.
    fixed = r * (B - 1) // 2
    dim = fixed + r
    alphabet = 1 << dim
    weight = Counter({frozenset({0}): 1})
    for i in range(dim):
        if i == fixed:
            unsafe = Fraction(sum(m for s, m in weight.items() if 1 in s),
                              alphabet ** fixed)
            assert unsafe < Fraction(1, 2 ** r)
        if i == dim - 1:
            count = 0
            for s, m in weight.items():
                if 1 in s or 2 * len(s) != alphabet:
                    continue
                for v in range(alphabet):
                    # Off excludes the target, on accepts iff outside.
                    assert (1 in extend(s, v)) == (v not in s)
                    count += m * (v not in s)
            break
        nxt = Counter()
        for s, m in weight.items():
            for v in range(alphabet):
                nxt[extend(s, v)] += m
        weight = nxt
        assert sum(weight.values()) == alphabet ** (i + 1)
    usable = Fraction(count, alphabet ** dim)
    assert usable == prod(1 - Fraction(1, 2 ** i) for i in range(1, dim)) / 2
    assert usable >= Fraction(1, 8)
    print("dimension, unsafe, usable given survival", dim, unsafe, usable)


def naive():
    # Earliest attainable rule is all zeros. Fixing its truth value on
    # this raw channel class loses the ability to choose either permission.
    for m in range(1, 7):
        for clamp in product((0, 1, None), repeat=m):
            values = {any(x) for x in product((0, 1), repeat=m)
                      if all(y is None or x[i] == y for i, y in enumerate(clamp))}
            assert (len(values) == 1) == (1 in clamp or None not in clamp)
    print("direct OR placement sizes", 6)


def trace(ports, cut0):
    # Four frozen inputs, with the second and fourth described as lists.
    # The two list outputs are monotone despite reading negative literals.
    probes = set()

    def test(i):
        probes.add(i)
        return i in ports

    p0 = len(ports & early) >= cut0

    def rule(a, b, c):
        if not test(a):
            return False
        if test(b):
            return True
        if not test(c):
            return False
        return True

    p1 = rule(49 if p0 else 1, 2, 39)
    subset, cut = late[p0, p1]
    p2 = len(ports & subset) >= cut
    p3 = rule(36 if p2 else 38, 3 if p0 else 7, 51 if p1 else 54)
    return (p0, p1, p2, p3), probes


# Three data and two dummy classes. The first support is allowed to
# distinguish individual wires, and the late one is matched on a cell.
classes = [set(range(12 * i, 12 * i + 12)) for i in range(5)]
dummy = classes[3] | classes[4]
pads = set(range(60, 68))
early = pads | {i for i in range(60) if i % 3 == 0}
late = {(a, b): ({i for i in range(60) if i % 2 == b}
                  | (pads - {60 + 2 * a + b}), 18 - 4 * a + b)
        for a, b in product((0, 1), repeat=2)}


def chain(cut0):
    window = [x for x in product((0, 1), repeat=3) if 1 <= sum(x) <= 2]
    kept = failed = rejected = 0
    for order in permutations(sorted(pads)):
        refs = [dummy | set(order[:j]) for j in range(9)]
        path = [trace(z, cut0) for z in refs]
        assert [a for a, _ in path] == sorted(a for a, _ in path)
        for j in (3, 4, 5):
            p, read = path[j]
            subset, _ = late[p[:2]]
            survives = True
            # Expose the high exit from its first index and the low exit
            # in reverse from its last index.
            for i, support, need in ((0, early, 3), (2, subset, 2)):
                same = [a for a, (q, _) in enumerate(path) if q[:i+1] == p[:i+1]]
                end = min(same) if p[i] else max(same)
                dist = len((refs[end] ^ refs[j]) & support)
                survives &= dist >= need
            sites = [min((group & subset) - read) for group in classes]
            assert set(sites).isdisjoint(read)
            if not survives:
                rejected += 1
            for x in window:
                changed = (refs[j] - {sites[3]}) | {sites[i] for i in range(3) if x[i]}
                assert len(changed & subset) - len(refs[j] & subset) == sum(x) - 1
                result = trace(changed, cut0)[0]
                if survives:
                    assert result == p
                    kept += 1
                else:
                    failed += int(result != p)
    return kept, rejected, failed


def both():
    # A centered switch leaves no room for the three-hit margin on the
    # tiny chain, independently of the later tests. Keep this null control.
    centered = chain(13)
    print("centered early switch", centered)
    assert centered[:2] == (0, 3 * 40320)
    high, low = chain(10), chain(15)
    print("high and low scenarios", high, low)
    assert all(c[0] and c[1] for c in (high, low))
    kept, rejected, failed = map(sum, zip(high, low))
    assert failed
    print("protected window words, excluded indices, mismatches on excluded words",
          kept, rejected, failed)


if __name__ == "__main__":
    balance()
    rank_counts(3, 2)
    rank_counts(3, 3)
    naive()
    both()
