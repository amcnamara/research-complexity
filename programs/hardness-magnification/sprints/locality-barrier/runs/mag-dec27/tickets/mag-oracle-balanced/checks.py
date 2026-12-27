"""Finite combinatorial controls. Run with python3 -B, without -O."""

from collections import Counter, defaultdict
from functools import reduce
from itertools import combinations, combinations_with_replacement, product
from math import comb
from operator import xor
from random import Random


def bits(word):
    while word:
        low = word & -word
        yield low.bit_length() - 1
        word ^= low


def value(columns, word):
    return reduce(xor, (columns[j] for j in bits(word)), 0)


def mask(positions):
    return sum(1 << j for j in positions)


def middle(size):
    return [mask(rows) for rows in combinations(range(size), size // 2)]


def two_edges():
    # Representatives of the parallel and nonparallel disjoint-edge orbits.
    # Count translation choices given a full rank linear map.
    for m in range(2, 8):
        b = 1 << m
        hits = Counter()
        maps = 0
        for hi, lo in product(range(1, b), repeat=2):
            if hi == lo:
                continue
            maps += 1

            def cell(x):
                return 2 * ((x & hi).bit_count() % 2) + ((x & lo).bit_count() % 2)

            for kind, ends in (("one", [(0, 1)]),
                               ("parallel", [(0, 1), (2, 3)]),
                               ("other", [(0, 1), (2, 6)])):
                if kind == "other" and b == 4:
                    continue
                required = {}
                for x, y in ends:
                    if cell(x ^ y) != 1:
                        break
                    idx = cell(x) >> 1
                    if required.setdefault(idx, x ^ y) != x ^ y:
                        break
                else:
                    hits[kind] += (b // 4) ** (2 - len(required))
        total = maps * (b // 4) ** 2
        assert maps == (b - 1) * (b - 2)
        assert hits["one"] * (b - 1) == total
        assert hits["parallel"] * 2 * maps == b * total
        if b > 4:
            assert hits["other"] * 2 * maps == total
        print("matching B, maps, samples, hits", b, maps, total, dict(hits))


def anchor_basis(blocks):
    span = {0}
    pivots = defaultdict(list)
    for q, col in blocks.items():
        base = Counter(col).most_common(1)[0][0]
        available = iter(i for i, x in enumerate(col) if x == base)
        for i, x in enumerate(col):
            d = x ^ base
            if d not in span:
                pivots[q].append((i, next(available)))
                span |= {a ^ d for a in span}
    return span, pivots


def oriented(lit, pairs, parameters, b):
    # Fixed compensating edits depend only on the endpoints, not orientations.
    endpoints = mask(j for pair in pairs for j in pair)
    assert endpoints.bit_count() == 2 * len(pairs)
    gap = (lit & endpoints).bit_count() - len(pairs)
    filler = [i for i in range(b) if not (endpoints >> i & 1)
              and (lit >> i & 1) == int(gap < 0)]
    fixed = (lit & ~endpoints) ^ mask(filler[:abs(gap)])
    word = fixed | mask(i if parameters >> i & 1 else j for i, j in pairs)
    assert word.bit_count() == b // 2
    return word


def span_of(col):
    span = {0}
    for x in col:
        span |= {y ^ x ^ col[0] for y in span}
    return span


def has_matching(col, target, rows, span):
    if span == target:
        return True
    for i, j in combinations(rows, 2):
        d = col[i] ^ col[j]
        if d not in span and has_matching(col, target, rows - {i, j},
                                          span | {x ^ d for x in span}):
            return True
    return False


def basis_tests():
    for b, colors in ((4, 4), (6, 4), (8, 4), (8, 8)):
        tests, failures = 0, []
        words = middle(b)
        for col in combinations_with_replacement(range(colors), b):
            tests += 1
            span = span_of(col)
            live = {value(col, w) for w in words}
            if not has_matching(col, span, set(range(b)), {0}):
                failures.append(col)
                continue
            assert len(live) == len(span)
            if colors == 4:
                actual, pivot = anchor_basis({0: col})
                assert actual == span
                pairs = pivot.get(0, [])
                for lit in [words[0], words[-1], mask(range(0, b, 2))]:
                    images = [value(col, oriented(lit, pairs, mask(chosen), b))
                              for k in range(len(pairs) + 1)
                              for chosen in combinations([i for i, _ in pairs], k)]
                    assert len(images) == len(live) and set(images) == live
        assert failures == ([(0, 1, 2, 3)] if b == 4 else [])
        print("basis B, colors, multisets, failures", b, colors, tests, failures)


def swap(v, selected):
    for i, j in selected:
        if (v >> i ^ v >> j) & 1:
            v ^= (1 << i) | (1 << j)
    return v


def transports():
    rng = Random(2701)
    h, b, p, literal = 6, 8, 21, 0b11110000
    words = middle(b)
    tested = Counter()
    for test in range(100):
        # Force rank zero, one, or two, with varied pivot placement.
        q1, q2 = rng.sample([v for v in range(1 << h) if v != p], 2)
        cols = {}
        for q in range(1 << h):
            if q == p:
                continue
            base = rng.randrange(4)
            palette = [0]
            if test % 5 == 1:
                palette = [0, 3]
            elif test % 5 == 2:
                palette = [0, 1] if q == q1 else [0, 2] if q == q2 else [0]
            elif (test % 5 == 3 and q == q1) or test % 5 == 4:
                palette = range(4)
            cols[q] = [base ^ rng.choice(palette) for _ in range(b)]
        span, pivots = anchor_basis(cols)
        possible = {rng.randrange(4)}
        offset = next(iter(possible))
        for col in cols.values():
            possible = {x ^ value(col, w) for w in words for x in possible}
        assert len(span) == len(possible)
        names = [p, *pivots]
        reserved = 0
        while len(set(v & reserved for v in names)) < len(names):
            a, c = next((a, c) for a, c in combinations(names, 2)
                        if a & reserved == c & reserved)
            reserved |= (a ^ c) & -(a ^ c)
        assert reserved.bit_count() <= len(pivots)
        free = [i for i in range(h) if not reserved >> i & 1]
        swaps = list(zip([i for i in free if p >> i & 1],
                         [i for i in free if not p >> i & 1]))
        family = {swap(p, moves): moves for k in range(len(swaps) + 1)
                  for moves in combinations(swaps, k)}
        kinds = {v & reserved: edges for v, edges in pivots.items()}
        a, c = rng.sample(words, 2)
        assert len(family) == 2 ** len(swaps)
        parameters = [rng.randrange(1 << b) for _ in range(1 << h)]

        def block(v):
            if v in family:
                return c if parameters[v] & 1 else a
            return oriented(literal, kinds.get(v & reserved, []), parameters[v], b)

        for i, moves in family.items():
            assert swap(i, moves) == p
            assert {swap(v, moves) for v in family} == set(family)
            assert all(swap(q, moves) not in family for q in pivots)
            points = [(swap(q, moves), j)
                      for q, edges in pivots.items() for j, _ in edges]

            def response():
                return reduce(xor, (value(col, block(swap(q, moves)))
                                    for q, col in cols.items()), offset)

            hits = Counter()
            for choice in range(1 << len(points)):
                for j in bits(choice):
                    v, pos = points[j]
                    parameters[v] ^= 1 << pos
                old, y = block(i), response()
                hits[y] += 1
                parameters[i] ^= 1
                assert block(i) != old and response() == y
                parameters[i] ^= 1
                for j in bits(choice):
                    v, pos = points[j]
                    parameters[v] ^= 1 << pos
            assert hits == Counter(possible)
            tested[len(points), len(pivots)] += 1
    assert set(tested) == {(0, 0), (1, 1), (2, 1), (2, 2)}
    print("transports by (rank, pivot blocks)", dict(tested))


def layers():
    for a in (4, 8, 12, 16):
        col = [i % 4 for i in range(a)]
        counts = Counter((f.bit_count(), value(col, f)) for f in range(1 << a))
        size = comb(a, a // 2)
        assert all(4 * z <= size + 3 * (1 << (a // 2)) for z in counts.values())
        bins = [counts[a // 2, j] for j in range(4)]
        print("layer a, four classes", a, bins)
        if a == 4:
            # Small obstruction from the four different columns.
            assert bins == [0, 2, 2, 2]
            continue
        assert min(bins) > 0
        if a == 8:
            # Three covered blocks with fixed exterior of the face.
            labels = [(j, rank) for j, z in enumerate(bins) for rank in range(z)]
            fibers = Counter((x ^ y ^ z, i, j, k)
                             for (x, i), (y, j), (z, k) in product(labels, repeat=3))
            assert sum(fibers.values()) == size ** 3
            assert max(fibers.values()) == fibers[0, 0, 0, 0] == 4 ** 2
            assert len(fibers) <= 4 * max(bins) ** 3
            print("three blocks, inputs, images, largest fiber",
                  size ** 3, len(fibers), max(fibers.values()))


def guard():
    n, m = 7, 5
    rows = [1, 2, 4, 8, 16, 3, 5]
    code = {mask(j for j, r in enumerate(rows) if (v & r).bit_count() & 1)
            for v in range(1 << m)}
    names = [mask(v for v in range(1 << n) if v >> j & 1) for j in range(n)]
    names += [((1 << (1 << n)) - 1) ^ x for x in names]
    packs, loc = [], {}
    for v in range(1 << n):
        if v in loc:
            continue
        group = {v ^ c for c in code}
        loc.update((u, len(packs)) for u in group)
        pack = mask(group)
        assert all(((x ^ y) & pack).bit_count() > 12 for x, y in combinations(names, 2))
        packs.append(pack)
    assert len(packs) == 1 << (n - m)

    def trace(w):
        out = []
        for pack in packs:
            matches = [(j, bool((name ^ w) & pack)) for j, name in enumerate(names)
                       if ((name ^ w) & pack).bit_count() <= 6]
            assert len(matches) == 1
            out.extend(matches)
        assert len({j for j, _ in out}) == 1
        assert sum(active for _, active in out) <= 6
        return out

    checked = Counter()
    for fixed in combinations(range(n), n - m):
        prefix = mask(fixed)
        for p in range(1 << n):
            if p & ~prefix:
                continue
            block = [v for v in range(1 << n) if v & prefix == p]
            for j in bits(((1 << n) - 1) ^ prefix):
                baseline = names[j]
                for x, y in combinations(block, 2):
                    together = loc[x] == loc[y]
                    equal = ((x ^ y) >> j & 1) == 0
                    w = baseline
                    used = {p}
                    for idx in sorted({loc[x], loc[y]}):
                        v = next(u for u in bits(packs[idx]) if u & prefix not in used)
                        used.add(v & prefix)
                        w ^= mask([v, v ^ (1 << j)])
                    if equal:
                        mate = x ^ (1 << j)
                        one, two = w ^ mask([mate, x]), w ^ mask([mate, y])
                    else:
                        one, two = w, w ^ mask([x, y])
                    assert one ^ two == mask([x, y])
                    assert trace(one) == trace(two)
                    for word in (one, two):
                        edits = word ^ baseline
                        assert edits.bit_count() <= 6
                        net = Counter()
                        for u in bits(edits):
                            net[u & prefix] += 1 - 2 * (u >> j & 1)
                        assert not any(net.values())
                    checked[together, equal] += 1
    assert sum(checked.values()) == comb(n, n - m) * len(packs) * m * comb(1 << m, 2)
    print("guard by (same pack, equal literal)", dict(checked))


if __name__ == "__main__":
    assert __debug__
    two_edges()
    basis_tests()
    transports()
    layers()
    guard()
