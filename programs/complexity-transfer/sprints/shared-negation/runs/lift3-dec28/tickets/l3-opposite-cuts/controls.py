"""Finite checks for the paired tree, sparse score, queries and edge price."""

from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, product
from fractions import Fraction
from math import comb, factorial, isclose, log2


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def flags(rows):
    """Singleton unit propagation and simultaneous arc filtering on edge masks."""
    units = 0
    can_zero = can_one = sum(set(b for e, _ in rows for b in bits(e)))
    while True:
        old = units, can_zero, can_one
        for e, allowed in rows:
            for x in allowed:
                for y in allowed:
                    need = (x ^ y) & ~units
                    if need.bit_count() == 1:
                        units |= need
            live = [x for x in allowed if not (x & ~can_one or (e ^ x) & ~can_zero)]
            for bit in bits(e):
                if not any(x & bit for x in live):
                    can_one &= ~bit
                if all(x & bit for x in live):
                    can_zero &= ~bit
        if (units, can_zero, can_one) == old:
            break
    lower = any(all(i == j or 0 in s for j, (_, s) in enumerate(rows))
                and any(x & ~units == 0 for x in a) for i, (_, a) in enumerate(rows))
    upper = all(any(not (x & ~can_one or (e ^ x) & ~can_zero) for x in s)
                for e, s in rows)
    return bool(lower), bool(upper)


def checks_tree(m=3, extra=False):
    # One source, routing forks, m pairs, and two independent terminal flags.
    # The small tests replace hard pieces by their exact demand menus.
    stem, right, fork, left = 1, 2, 4, 8
    path = [1 << (4 + i) for i in range(m + 1)]
    leaves = [1 << (5 + m + i) for i in range(m)]
    a, b = 1 << (5 + 2 * m), 1 << (6 + 2 * m)
    before, after = 2 * b, 4 * b
    words = range(8 * b if extra else 2 * b)
    pins = {}

    def possible(e, allowed):
        if (e, allowed) not in pins:
            pins[e, allowed] = sum(1 << w for w in words if w & e in allowed)
        return pins[e, allowed]

    def terminal(e, on):
        return e, ((0, e) if on else (0,))

    count = Counter()
    for r, l, h, k, *data in product(range(2), repeat=4 + 2 * m + 2 * extra):
        end = after if extra else path[-1]
        x0, y0 = data[-2:] if extra else (1, 1)
        rows = [(stem, (stem,)), (7, (0, stem + right, right + fork, stem + fork)),
                terminal(right, r), (fork + left + path[0], (0, fork + left + path[0])),
                terminal(left, l), (end + a + b, (0, end + a + b)),
                terminal(a, h), terminal(b, k)]
        if extra:
            rows.extend([terminal(path[-1] + before, x0), terminal(before + after, y0)])
        pairs = list(zip(data[:2 * m:2], data[1:2 * m:2]))
        for i, (x, y) in enumerate(pairs):
            p, q, t = path[i], path[i + 1], leaves[i]
            rows.append((p + q + t, (0, p + q) + ((p + t, q + t) if x else ())))
            rows.append(terminal(t, y))
        valid = -1
        for e, allowed in rows:
            valid &= possible(e, allowed)
        decision = bool(r or l and (any(x and y for x, y in pairs) or x0 and y0 and h and k))
        assert bool(valid) == decision
        assert flags(rows) == (decision, decision)
        count[decision] += 1
    print("Extra pair" if extra else "Tree", "negative and positive", count[False], count[True])


def checks_cycle():
    # All three local lists on a triangle. Nonempty affine hulls are either
    # the lists themselves or, for a missing fourth value, the full square.
    edges = (3, 6, 5)
    menus = [tuple(w for w in range(8) if w & ~e == 0) for e in edges]
    z_limit, w_limit = 2, 6
    scores = {}
    signs = Counter()
    for word in range(1 << 12):
        rows = [(e, tuple(w for j, w in enumerate(ms) if word >> (4 * i + j) & 1))
                for i, (e, ms) in enumerate(zip(edges, menus))]
        coherent = any(all(w & e in s for e, s in rows) for w in range(8))
        affine = any(all(len(s) == 3 or w & e in s for e, s in rows) for w in range(8))
        a, b = flags(rows)
        assert a <= affine and coherent <= b
        signs[coherent, affine] += 1
        zeros = [int(0 in s) for e, s in rows]
        enabled = Counter(j for e, s in rows for j in bits(e) if any(t & j for t in s))
        marked = sum(j for j in enabled if enabled[j] == 2)
        best = 0
        reached = set()
        for j in range(3 - z_limit, 4):
            if sum(zeros) < j:
                continue
            reached = {i for i, z in enumerate(zeros) if sum(zeros) - z >= j}
            for _ in range(3):
                reached |= {i for i, e in enumerate(edges)
                            if any(e & marked & edges[k] for k in reached)}
            total = sum(len(rows[i][1]) for i in reached)
            score = 1 + (w_limit + 2) * (j - 3 + z_limit) + min(w_limit + 1, total)
            assert score > best
            best = score
        scores[word] = best
        if best and (best - 1) % (w_limit + 2) <= w_limit:
            assert (best - 1) // (w_limit + 2) == sum(zeros) - 3 + z_limit
            assert (best - 1) % (w_limit + 2) == total
            crossing = sum(q for q in (1, 2, 4)
                           if sum(bool(edges[i] & q) for i in reached) == 1)
            local = any(not (w & crossing) and all(
                len(s) == 3 or w & e in s for i, (e, s) in enumerate(rows) if i in reached)
                        for w in range(8))
            assert local == affine
    for word, score in scores.items():
        for b in bits(word):
            assert scores[word ^ b] <= score
    print("Triangle, coherent, gap and inconsistent", signs[1, 1], signs[0, 1], signs[0, 0])


def subsets(d):
    s = d
    while True:
        yield s
        if not s:
            break
        s = (s - 1) & d


def bundle_flags(table, downward=True):
    # Each entry gives the exact affine projection of one region.
    live = {}
    for boundary, relation in table:
        for d in subsets(boundary):
            z = {value & d for value in relation}
            live[d] = live.get(d, z) & z
    while True:
        nxt = {d: z.copy() for d, z in live.items()}
        for big, values in live.items():
            for small in subsets(big):
                nxt[small] &= {v & small for v in values}
                if downward:
                    nxt[big] &= {v for v in values if v & small in live[small]}
        if live == nxt:
            return bool(live[0])
        live = nxt


def checks_bundles():
    # The first and last blocks constrain two bits each. The middle block
    # connects the bundles via a relation in four bits.
    obstruction = [(3, [1]), (15, [0, 5, 10, 15]), (12, [0])]
    assert bundle_flags(obstruction, downward=False)
    assert not bundle_flags(obstruction)
    # Complete enumeration of affine choices for the first block and all
    # linear spaces for the middle and last blocks.
    def spaces(words):
        result = {frozenset({0})}
        for w in words:
            result |= {s | frozenset(x ^ w for x in s) for s in result if w not in s}
        return result

    starts = {frozenset(x ^ a for x in s) for s in spaces(range(4)) for a in range(4)}
    middles = spaces(range(16))
    ends = spaces(range(0, 16, 4))
    count = Counter()
    for root, middle, end in product(starts, middles, ends):
        expected = any(v & 3 in root and v & 12 in end for v in middle)
        # Here the only root catalogue region is the first block.
        marked = middle | end | {x ^ y for x in root for y in root}
        while True:
            more = {x ^ y for x in marked for y in marked}
            if marked == more:
                break
            marked = more
        assert bool(marked & root) == expected
        assert bundle_flags([(3, root), (15, middle), (12, end)]) == expected
        count[expected] += 1
    print("Bundle negative and positive, upward-only witness", count[False], count[True], 1)


def checks_queries(d=4):
    # Coordinates are the reference form (high bit) and its d independent
    # single-site differences. The reference uses p + q at every site.
    size = 1 << d
    spaces = {frozenset({0})}
    for v in range(1, 2 * size):
        spaces |= {space | frozenset(x ^ v for x in space)
                   for space in spaces if v not in space}

    def outputs(x, y):
        # Full set of signatures over all choices on the product of lists.
        return {((1 ^ (site.bit_count() % 2)) << d) | (site ^ leaf)
                for site in range(size) if not site & ~x
                for leaf in range(size) if not leaf & ~y}

    signatures = {}
    for x, y in product(range(size), repeat=2):
        values = outputs(x, y)
        assert (0 in values) == bool(x & y)
        if x ^ y == size - 1:
            signatures[x] = values
    orthogonal = {v: {w for w in range(2 * size) if (v & w).bit_count() % 2 == 0}
                  for v in range(2 * size)}
    for space in spaces:
        eligible = set.intersection(*(orthogonal[v] for v in space))
        failed = {x for x, vals in signatures.items() if not eligible & vals}
        assert failed == {x for x in signatures if size | x in space}
        assert 2 * len(failed) <= len(space)
    widths = []
    for r in range(1, d + 2):
        prefixes = range(1 << (d + 1 - r))
        for prefix in prefixes:
            base = size | (prefix << (r - 1))
            space = frozenset((i ^ b) for i in range(1 << (r - 1)) for b in (0, base))
            assert space in spaces and len(space) == 1 << r
            for x in signatures:
                assert (size | x in space) == (x >> (r - 1) == prefix)
        widths.append(len(prefixes))
    print("Query spaces and sharp counts", len(spaces), widths)


def checks_price():
    n = 4
    cube = range(1 << n)
    edges = [(x, x + bit) for x in cube for bit in bits((1 << n) - 1 - x)]
    mono = [tuple((word >> x) & 1 for x in cube)
            for word in range(1 << len(cube))
            if all((word >> x) & 1 <= (word >> y) & 1 for x, y in edges)]
    assert len(mono) == 168
    chains = []
    for order in permutations(range(n)):
        path = [0]
        for i in order:
            path.append(path[-1] | (1 << i))
        chains.append(list(zip(path, path[1:])))
    biases = [1 / 8, 1 / 4, 1 / 2, 3 / 4, 7 / 8]

    def price(labels, projection=None):
        fiber = defaultdict(list)
        for x in cube:
            fiber[labels[x]].append(x)
        # Distinct messages are needed within each fiber on the diagonal.
        for xs in fiber.values():
            for x, y in permutations(xs, 2):
                assert x & ~y or y & ~x
        bound = log2(max(map(len, fiber.values())))
        changes = [(x, y) for x, y in edges if labels[x] != labels[y]]
        num = sum(factorial(x.bit_count()) * factorial(n - 1 - x.bit_count())
                  for x, y in changes)
        assert num == sum(labels[x] != labels[y] for path in chains for x, y in path)
        assert num / factorial(n) >= n * (1 - bound / n) ** 1.5 / 4 - 1e-12
        for p in biases:
            weight = [p ** x.bit_count() * (1 - p) ** (n - x.bit_count()) for x in cube]
            loss = 0
            for xs in fiber.values():
                mass = sum(weight[x] for x in xs)
                loss += sum(weight[x] * log2(mass / weight[x]) for x in xs)
            influence = sum(weight[x] / (1 - p) for x, y in changes)
            entropy = -p * log2(p) - (1 - p) * log2(1 - p)
            assert loss >= (n - influence) * entropy - 1e-12
            assert loss <= min(n * entropy, bound) + 1e-12
            if projection is not None:
                assert isclose(loss, (n - projection) * entropy, abs_tol=1e-12)
                assert num == projection * factorial(n)

    pairs = 0
    for f, g in combinations_with_replacement(mono, 2):
        price(tuple(zip(f, g)))
        pairs += 1
    for mask in cube:
        price([x & mask for x in cube], mask.bit_count())
    print("Export pairs, projections, biases, chains", pairs, len(cube), len(biases), len(chains))


def checks_sample():
    # Two overlapping blocks, a singleton, repeated x bits, an extra
    # parity output, and separate pure observations at the decoder.
    cube = range(16)
    left = [(x & 3, (x & 6) | ((x.bit_count() & 1) << 3), x & 8) for x in cube]
    right = [(y & 3, y & 6, y & 8) for y in cube]
    widths = [(2, 2), (3, 2), (1, 1)]
    out = {}
    for x, y in product(cube, repeat=2):
        a, b, c = left[x]
        d, e, f = right[y]
        taps = (bool(a & d), bool(b & e), bool(c & f), bool((b & 8) and e))
        assert any(taps[:3]) == bool(x & y)
        out[x, y] = (x == 15, y == 0, *taps)
    cases = collisions = 0
    for size in (1, 2, 3):
        for cols in combinations_with_replacement(cube, size):
            ids = [tuple(out[x, y] for y in cols) for x in cube]
            collisions += len(set(ids)) < len(cube)
            for q in (1, 2):
                records = set()
                for x in cube:
                    diag = right[15 ^ x]
                    extra = tuple(a if width > q or all(right[y][i] != diag[i] for y in cols)
                                  else None for i, (a, (_, width)) in enumerate(zip(left[x], widths)))
                    records.add((ids[x], extra))
                assert len(records) == len(cube)
                cases += 1
    assert collisions
    # Integrate p^t (1-p)^(4-t) exactly over the middle half.
    def prob(t):
        def moment(k):
            return 2 * (Fraction(3, 4) ** (k + 1) - Fraction(1, 4) ** (k + 1)) / (k + 1)

        return sum((-1) ** j * comb(4 - t, j) * moment(t + j) for j in range(5 - t))

    for i, (a, b) in enumerate(widths):
        dist = Counter()
        for x in cube:
            dist[right[15 ^ x][i]] += prob(x.bit_count())
        assert sum(dist.values()) == 1
        draws = 32 * 2 ** b
        miss = sum(p * (1 - p) ** draws for p in dist.values())
        assert miss <= Fraction(2 ** b, draws + 1) < Fraction(1, 32)
    print("Sample lists with thresholds, collisions before extra data", cases, collisions)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Run without optimization to keep the assertions.")
    checks_tree()
    checks_tree(extra=True)
    checks_cycle()
    checks_bundles()
    checks_queries()
    checks_price()
    checks_sample()
