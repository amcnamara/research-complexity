"""Finite structural checks for sn-all-pairs. Run with Python 3.10 or later."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def subsets(xs, size):
    return [frozenset(z) for z in combinations(xs, size)]


def success(n):
    return Fraction(1, 2) + Fraction(n * n // 4, n * (n - 1))


def control():
    for n in range(2, 65):
        a = n // 2
        fail = Fraction(comb(a, 2) + comb(n - a, 2), 2 * comb(n, 2))
        assert fail == 1 - success(n)
        for z in range(n + 1):
            assert z * (n - 1) <= z * (z - 1) + n * n // 4
            assert comb(z, 2) + comb(n - z, 2) >= 2 * comb(n, 2) * fail
    first, second = set(range(6)), set(range(6, 12))

    def bits(x):
        a, b = len(x & first) >= 3, len(x & second) >= 3
        k, l = len(x) >= 7, len(x) >= 5
        guard = k or (b and l)
        base = k or (a and b)
        return base, base or ((a or b) and l), guard

    pins = 0
    for n in range(12, 18):
        full = set(range(n))
        for e in subsets(full, 2):
            x = set(sorted(first - e)[:4])
            x.add(min(full - e - x))
            y = set(e) | set(sorted(second - e)[:4])
            for word, high in ((x, False), (y, True)):
                assert bits(word) == (False, True, high)
                for labels in product((False, True), repeat=2):
                    out = word - e
                    for i, use_d in zip(sorted(e), labels):
                        signal = bits(word - {i})[1] if use_d else bits(word | {i})[0]
                        if not signal:
                            out.add(i)
                    assert (bits(out)[2] != high) == all(z == high for z in labels)
                pins += 1
    print("balanced lengths 2..64, adverse pins", pins)


def changed(signals):
    return tuple(not signal for signal in signals)


def strict():
    # All local cases of (23), checking the required order of the images.
    for f, term, clause in product((False, True), repeat=3):
        if term <= f <= clause:
            for z in product((False, True), repeat=2):
                signals = tuple(term or (clause and a) for a in z)
                assert all((u <= v if f else v <= u)
                           for u, v in zip(changed(signals), changed(z)))
                if term or not clause:
                    assert signals == (f, f)
    print("strict augmentation, both signs")


def marker_cases(m, ell, width):
    # The small instances test the row property and the logical implications.
    # The asymptotic length and probability bounds are by hand.
    vertices = frozenset(range(m))
    edges = subsets(vertices, 2)
    rows = subsets(vertices, width)
    all_rows = (1 << len(rows)) - 1
    hit = {i: sum(1 << r for r, row in enumerate(rows) if i in row) for i in vertices}
    contains = {e: hit[i] & hit[j] for e in edges for i, j in [sorted(e)]}

    def meet(x):
        mask = 0
        for i in x:
            mask |= hit[i]
        return mask

    def kl(word):
        v, p, q = word
        return (any(e <= v and em & p == em for e, em in contains.items()),
                all(e & v or em & q for e, em in contains.items()))

    tests = []
    for e in edges:
        for x in subsets(vertices - e, ell):
            assert contains[e] & ~meet(x)
            lo = (x, contains[e], all_rows ^ meet(x))
            hi = (vertices - x, meet(x), all_rows ^ contains[e])
            assert kl(lo) == kl(hi) == (False, True)
            for word, g in ((lo, False), (hi, True)):
                v, p, q = word
                for bits in product((False, True), repeat=2):
                    image = (v - e) | {i for i, b in zip(sorted(e), bits) if not b}
                    k, l = kl((image, p, q))
                    preserved = (k or (g and l)) == g
                    if all(b == g for b in bits):
                        assert not preserved
            tests.append((e, x, lo, hi))
    conflicts = 0
    for e, x, (v, p, q), _ in tests:
        for d, c, _, (w, a, b) in tests:
            if e & d and d & x and e & c and not x & c:
                assert v <= w and p & a == p and q & b == q
                conflicts += 1
    assert conflicts > 0
    print("markers m, label, rows, requests per sign, conflicts",
          m, ell, len(rows), len(tests), conflicts)


def tag_signal(t, i, d):
    # A single bitmask stores all possible residues for a given rank.
    residues = [1] + [0] * (d - 1)
    all_residues = (1 << d) - 1
    for j in t - {i}:
        w = (j - (j < i)) % d
        for size in range(d - 1, 0, -1):
            z = residues[size - 1]
            residues[size] |= ((z << w) | (z >> (d - w))) & all_residues
    return residues[-1]


def colors(d):
    tags = frozenset(range(2 * d - 1))
    palette = frozenset(range(d))
    sets = [z for a in subsets(palette, d // 2) for z in (a, palette - a)]
    fail = len(sets) * (1 - success(d))
    for i, j in combinations(palette, 2):
        assert sum(i in z and j in z for z in sets) == fail
        assert sum(i not in z and j not in z for z in sets) == fail
    edges = {}
    for rank in range(len(tags) + 1):
        for t in subsets(tags, rank):
            incident = []
            for i in tags:
                s = t - {i}
                mask = tag_signal(t, i, d)
                if len(s) < d - 1:
                    assert mask == 0
                if len(s) != d - 1:
                    continue
                color = (sum(s) + sum(j not in s for j in range(i))) % d
                assert mask == 1 << ((color - i) % d)
                incident.append(color)
                if i not in t:
                    edges[t, i] = color
                else:
                    assert color == edges[s, i] == (sum(t) - sum(j in t for j in range(i))) % d
            if rank in (d - 1, d):
                assert sorted(incident) == list(range(d))
    print("degree, colored inclusions", d, len(edges))


def convolution(a, b, low, high):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if low <= i + j <= high:
                out[i + j] = out.get(i + j, 0) + x * y
    return out


def dyadic():
    # At level j, words counts admissible assignments of fixed deviation.
    # Steps counts all one-coordinate insertions where both ends qualify.
    words = {-1: 1, 0: 2, 1: 1}
    steps = {-1: 2, 0: 2}
    price = Fraction(0)
    for j in range(1, 13):
        m, w = 1 << j, j * j
        price += Fraction(2 * (2*w + 5) * (2*(j-1)**2 + 5), m)
        assert price <= 1062
        if j > 1:
            steps = {i: 2*z for i, z in convolution(steps, words, -w, w - 1).items()}
            words = convolution(words, words, -w, w)
        assert all(words[i] == words[-i] and words[i] >= words[i+1]
                   for i in range(max(words)))
        assert 24 * steps[0] >= 11 * m * words[0]
        if m >= 512:
            assert 16 * (steps[0] - 8 * words[0]) >= 7 * m * words[0]
        if j >= 7:
            lost = Fraction(m * words[0] // 2 - steps[0], m * words[0] // 2)
            assert (lost > 0) == (j >= 8)
            print("tags, loss fraction", m, f"{float(lost):.5g}")


def stress():
    # Artificial half-width one at every level forces clipping already at
    # eight leaves. Compare the positive recurrence with raw counts.
    length = 16
    values = range(2)
    levels = []
    for j in range(1, 5):
        mid = 1 << (j - 1)
        low, high = max(0, mid - 3), min(2 * mid, mid + 3)
        tables = {}
        for a, b in product(values, repeat=2):
            result = low + sum(any(a >= u and b >= r-u for u in values)
                               for r in range(low + 1, high + 1))
            assert result == min(high, max(low, a + b))
            tables[a, b] = result
        levels.append(tables)
        values = range(low, high + 1)
    admissible, wrong = set(), set()
    for x in range(1 << length):
        counts = [(x >> i) & 1 for i in range(length)]
        ok = True
        for j, tables in enumerate(levels):
            counts = [tables[a, b] for a, b in zip(counts[::2], counts[1::2])]
            ok = ok and all(abs(a - (1 << j)) <= 1 for a in counts)
        if ok:
            admissible.add(x)
        if counts[0] != x.bit_count():
            wrong.add(x)
    masks = [x for x in range(1 << length) if x.bit_count() <= 2]
    assert admissible and wrong
    assert all(x ^ flip not in wrong for x in admissible for flip in masks)
    print("stress words, two-bit tests, incorrect counts outside",
          len(admissible), len(admissible) * len(masks), len(wrong))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for these checks")
    control()
    strict()
    marker_cases(8, 2, 3)
    marker_cases(9, 3, 4)
    for degree in range(2, 7):
        colors(degree)
    dyadic()
    stress()
