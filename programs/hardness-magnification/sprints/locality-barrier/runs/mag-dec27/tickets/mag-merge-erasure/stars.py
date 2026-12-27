"""Finite checks of the adaptive comparison. No decision circuit search."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, isqrt


def neighbors(h, v):
    return [v ^ (1 << i) for i in range(h)]


def structural(h, points, threshold):
    """Addresses are little-endian prefix followed by high suffix bits."""
    counts = Counter(c for v in points for c in neighbors(h, v))
    heavy = {c for c in counts if counts[c] >= threshold}
    mass = sum(counts[c] for c in heavy)
    r = len(points)
    degrees = [sum(c in heavy for c in neighbors(h, v)) for v in points]
    assert sum(degrees) == mass
    assert sum(x*x for x in degrees) <= mass + 2 * len(heavy)**2
    if threshold**2 >= 4*r:
        assert mass <= 2*r
    light = defaultdict(set)
    for u, v in combinations(points, 2):
        if (u ^ v).bit_count() != 2 or (u ^ v) >> h:
            continue
        first = (u ^ v) & -(u ^ v)
        if (u ^ first) not in heavy and (v ^ first) not in heavy:
            light[u].add(v)
            light[v].add(u)
    for u, v in combinations(points, 2):
        assert len(light[u] & light[v]) <= max(6, 2*threshold)
    twice = sum(map(len, light.values()))
    assert twice**2 <= r * (twice + max(6, 2*threshold)*r*(r-1))
    return heavy, mass, twice // 2


def small_graphs():
    # Exhaust all subsets of two parities separately. Hamming distance
    # two preserves parity and each center has neighbors of one parity.
    tests = 0
    for parity in range(2):
        vertices = [v for v in range(32) if v.bit_count() % 2 == parity]
        for subset in range(1 << len(vertices)):
            points = [x for i, x in enumerate(vertices) if subset >> i & 1]
            structural(5, points, 3)
            tests += 1
    print("parity-class subsets", tests)


def label_trace(h, points, answers, threshold):
    counts = Counter()
    active = {}
    rows = [[] for _ in range(h)]
    used = set()
    for x, b in zip(points, answers):
        near = neighbors(h, x)
        # The assignment of a fresh query to a center precedes the answer.
        options = [(active[c], c, i) for i, c in enumerate(near) if c in active]
        if options:
            slot, center, index = min(options)
            rows[index].append((slot, b))
            used.add((center, x))
        for c in near:
            counts[c] += 1
            if counts[c] == threshold:
                active[c] = len(active)
    heavy, mass, edges = structural(h, points, threshold)
    assert heavy == set(active)
    bad = set()
    for c in heavy:
        at = set(neighbors(h, c)).intersection(points)
        skipped = [x for x in at if (c, x) not in used]
        assert len(skipped) <= threshold + 2*(len(active) - 1)
        for x, v in combinations(at, 2):
            if x in skipped or v in skipped:
                bad.add(tuple(sorted((x, v))))
    assert len(bad) <= (threshold + 2*len(active))*mass
    for row in rows:
        assert len(dict(row)) == len(row)
    return rows, edges + len(bad), len(active)


def weight(record, target):
    return (1 << len(record)) if all((target >> s) & 1 == b for s, b in record) else 0


def adaptive():
    h, depth, threshold, cap = 6, 10, 3, 2
    anchor = [1, 2, 4, 8, 16, 32]
    alternatives = [x for x in range(1 << h)
                    if x not in anchor and x.bit_count() == 3]
    mean = Counter()
    records = truncations = targets = 0
    paths = set()
    for answers in product(range(2), repeat=depth):
        points = []
        history = 0
        for j in range(depth):
            options = [x for x in (anchor if j < h else alternatives) if x not in points]
            points.append(options[history % len(options)])
            history = 2*history + answers[j]
        paths.add(tuple(points))
        rows, bound, slots = label_trace(h, points, answers, threshold)
        records += sum(map(len, rows))
        long = [i for i, row in enumerate(rows) if len(row) > cap]
        truncations += len(long)
        for target in range(32):
            for i, row in enumerate(rows):
                mean[i, target] += weight(row[:cap], target)
        # Average the discarded mass over the used slots. Padding inactive
        # slots leaves this average unchanged.
        occupied = {s for row in rows for s, _ in row[:cap]}
        assert len(occupied) <= depth
        loss = 0
        for bits in product(range(2), repeat=len(occupied)):
            target = sum(b << s for b, s in zip(bits, sorted(occupied)))
            hit = [i for i, row in enumerate(rows) if i not in long and weight(row, target)]
            loss += sum(weight(rows[i][:cap], target) for i in long)
            conflicts = 0
            for x, y in combinations(range(depth), 2):
                diff = points[x] ^ points[y]
                if diff.bit_count() == 2 and answers[x] != answers[y]:
                    if all(i in hit for i in range(h) if diff >> i & 1):
                        conflicts += 1
            assert conflicts <= bound
            targets += 1
        assert loss == len(long) << len(occupied)
    assert all(value == 1 << depth for value in mean.values())
    assert len(paths) > 100 and truncations
    print("adaptive paths, address lists, entries, truncations, targets, means",
          1 << depth, len(paths), records, truncations, targets, len(mean))


def dense_stars():
    # Two overlapping centers and an isolated third star. The large regime
    # uses the proof threshold, including centers of degree exactly D.
    h = 96
    tests = 0
    for extra in [0, 1, 6, 9, 20]:
        points = list(dict.fromkeys(x for c in [0, 3, (1 << 13) - 1]
                                    for x in neighbors(h, c)))
        points.extend((i+1) << h for i in range(extra))
        d = isqrt(4*len(points)-1) + 1
        for shift in range(0, len(points), 37):
            order = points[shift:] + points[:shift]
            rows, _, slots = label_trace(h, order, [1]*len(order), d)
            assert 3 <= slots <= isqrt(len(points))
            assert sum(map(len, rows)) > 0
            tests += 1
    print("overlapping star orders", tests)


def orbit_key(x, pairs):
    for i, j in pairs:
        if x >> i & 1 and not x >> j & 1:
            x ^= (1 << i) | (1 << j)
    return x


def branch_tests():
    # Code 1 is forced by these first successes of the adaptive tests.
    # All three positions used for direction i have their own suffixes.
    ntests = ties = 0
    for h in (6, 7, 8):
        for p in range(1 << h):
            if not 3 <= p.bit_count() <= h - 3:
                continue
            ones = [i for i in range(h) if p >> i & 1]
            zeros = [i for i in range(h) if i not in ones]
            pairs = list(zip(ones, zeros))[:3]
            for guess in (0, 1):
                pins = {}
                for i in range(h):
                    pins[(p ^ (1 << i)) | ((2*i) << h)] = 1-guess
                    pins[(2*i+1) << h] = 0
                    pins[(1 << i) | ((2*i+1) << h)] = 1
                keys = {}
                for x, value in pins.items():
                    key = orbit_key(x, pairs)
                    assert keys.setdefault(key, value) == value
                    assert (key & ((1 << h)-1)) != orbit_key(p, pairs)
                assert all(any(x ^ (1 << i) in pins and pins[x ^ (1 << i)] != b
                               for x, b in pins.items()) for i in range(h))
                assert len({x for x in range(1 << h)
                            if orbit_key(x, pairs) == orbit_key(p, pairs)}) == 8
                ntests += 1
                for chosen in product(range(2), repeat=len(pairs)):
                    sub = [pair for pair, b in zip(pairs, chosen) if b]
                    for x in pins:
                        y = x
                        for i, j in sub:
                            if ((x >> i) ^ (x >> j)) & 1:
                                y ^= (1 << i) | (1 << j)
                        assert keys[orbit_key(y, pairs)] == pins[x]
                        ties += 1
    print("conflict branches, transported pins", ntests, ties)


def large_parameters():
    for b in (256, 512, 1024, 2048):
        n = 1 << b
        q = n * b // 512
        d = isqrt(4*q-1) + 1
        r = b // 16
        # The exponential tail times the number of target words is below n^-8.
        assert n*n > 2048*q*(1 << (2*r)) * (isqrt(q) + 8*b + 2)
        removed = q * (2 + isqrt(2*d*q)) + 2*q*(d+2*isqrt(q)) + q
        edges = (n // (16 << r))**2 - removed
        assert edges > 0
        k = 3*b
        assert comb(k, 2)*(2*n*edges+(q*q+q)*comb(2*k, 2)**2) < edges**2
        print("log n, guaranteed pair count bits", b, edges.bit_length())


if __name__ == "__main__":
    adaptive()
    dense_stars()
    branch_tests()
    large_parameters()
    small_graphs()
