"""Finite combinatorial checks for the projection and incidence arguments."""

from collections import Counter, defaultdict
from functools import reduce
from itertools import combinations, product
from math import factorial, prod
from operator import xor
from random import Random


def boundary(arcs, edges):
    return reduce(xor, ((1 << arcs[e][0]) ^ (1 << arcs[e][1]) for e in edges), 0)


def support(x):
    while x:
        bit = x & -x
        yield bit.bit_length() - 1
        x ^= bit


def probabilities():
    total = 0
    for bins in range(2, 9):
        counts = [1] + [0] * ((1 << bins) - 1)
        for draws in range(1, 23):
            counts = [sum(counts[x ^ (1 << i)] for i in range(bins))
                      for x in range(1 << bins)]
            if draws % 2 == 0:
                a = draws // 2
                assert counts[0] == max(counts)
                assert counts[0] <= (2 * a * bins) ** a
                if a > 1:
                    assert counts[0] <= last * bins ** 2
                last = counts[0]
                total += 1
    print("even-draw distributions", total)

    # Integer sufficient conditions for both union bounds.  Here B is the
    # next power of two above or equal to n^4 log n, and sqrt(n) is integral.
    cases = 0
    for exponent in range(24, 129, 2):
        n = 1 << exponent
        b = 1 << (4 * exponent + (exponent - 1).bit_length())
        half = 1 << (exponent // 2)
        k, a = 512 * (n ** 2 // 32), b // half
        assert k >= 15 * n ** 2 and 4 * k * n <= a
        for d in (2, exponent, half):
            v = (b + d - 1) // d
            assert 2 * k * n <= v
            assert 4 * 48 * v * k < a ** 2
            cases += 1
    print("integer parameter checks", cases)


def small_graphs():
    for v, t, expected in ((5, 2, 4), (7, 3, 36), (8, 4, 267)):
        arcs = list(combinations(range(v), 2))
        counts = Counter(boundary(arcs, edges) for j in range(t + 1)
                         for edges in combinations(range(len(arcs)), j))
        assert max(counts.values()) == expected
        print("complete graph, cap, largest fiber", v, t, expected)

    # An untested dense pair defeats injectivity on the live set even if
    # every pair at distance below the girth has different residues.
    cycle = [(i, (i + 1) % 10) for i in range(10)]
    kernel = [x for x in range(1 << 10) if not boundary(cycle, support(x))]
    assert kernel == [0, 1023]
    assert boundary(cycle, support(341)) == boundary(cycle, support(682))
    print("cycle zero-residue words", kernel)


def toy_decision():
    # Explicit toy YES catalog, not an inner size test. Local words include
    # dense ones. Some live children are incompatible higher in the tree.
    graph = [(0, 1), (1, 2), (2, 0), (3, 3)]
    # Second map: column masks from four placements (repetitions allowed).
    placements = [(0, 1, 2, 2), (0, 2, 1, 1), (1, 1, 2, 2), (0, 0, 0, 0)]
    second = [reduce(xor, (1 << j for j in row), 0) for row in placements]

    def residue(x):
        return boundary(graph, support(x))

    def compress(y):
        return reduce(xor, (second[j] for j in support(y)), 0)

    yes = {x * 0x1111 for x in range(16) if x.bit_count() != 2}
    yes |= {1 << j for j in range(16)}
    yes |= {65535 ^ (1 << j) for j in range(16)}
    projection = {x & 15 for x in yes}
    assert all({x >> (4 * i) & 15 for x in yes} == projection for i in range(4))
    live = sorted(projection)
    classes = defaultdict(list)
    for x in live:
        classes[residue(x)].append(x)
    inverse = {compress(y): y for y in classes}
    assert len(inverse) == len(classes)
    words = []
    for x in range(16):
        y = residue(x)
        words.append((compress(y), x in live, classes[y].index(x) if x in live else 0))

    def decode(code):
        image, member, index = code
        return classes[inverse[image]][index] if member else None

    assert all(decode(words[x]) == (x if x in live else None) for x in range(16))
    assert any(words[a][0] == words[b][0] for a in live
               for b in range(16) if b not in live)
    pair_lists = [sorted({x >> (8 * i) & 255 for x in yes}) for i in range(2)]

    def join(i, a, b):
        if a is None or b is None:
            return None
        z = a + 16 * b
        return pair_lists[i].index(z) if z in pair_lists[i] else None

    outcomes = Counter()
    for x in range(1 << 16):
        local = [decode(words[x >> (4 * i) & 15]) for i in range(4)]
        ids = [join(i, *local[2 * i:2 * i + 2]) for i in range(2)]
        decision = False
        if None in local:
            outcomes["leaf"] += 1
        elif None in ids:
            outcomes["parent"] += 1
        else:
            full = pair_lists[0][ids[0]] + 256 * pair_lists[1][ids[1]]
            decision = full in yes
            outcomes["accepted" if decision else "root"] += 1
        assert decision == (x in yes)
    assert len(outcomes) == 4
    print("toy projection, residue classes, outcomes", len(live),
          sorted(map(len, classes.values())), dict(outcomes))


def directed_tours(arcs, start, unused, at):
    if not unused:
        assert at == start
        yield ()
        return
    for e in sorted(unused):
        u, v = arcs[e]
        if u == at:
            for tail in directed_tours(arcs, start, unused - {e}, v):
                yield (e,) + tail


def replay(record, arcs, queues, reverse):
    work = {key: list(es) for key, es in queues.items()}
    result = []
    for c, u, v, length in (reversed(record) if reverse else record):
        at = v if reverse else u
        for _ in range(length):
            edge = work[c, at].pop(0)
            assert arcs[edge][int(reverse)] == at
            at = arcs[edge][int(not reverse)]
            result.append(edge)
        assert at == (u if reverse else v)
    return tuple(reversed(result) if reverse else result)


def colored_tours():
    arcs = [(0, 1), (1, 2), (2, 0)] * 2 + [(0, 0), (1, 1), (2, 2)]
    edges = set(range(len(arcs)))
    walks = list(directed_tours(arcs, 0, edges, 0))
    assert len(walks) == 96 and len(set(walks)) == len(walks)
    assert len(walks) >= factorial(2) ** 3

    # Groups overlap. Small parameters exercise the counting identities,
    # not the asymptotic constants in the coloring lemma.
    groups = [{0, 2, 6, 8}, {1, 3, 4, 7}, {2, 4, 5, 6}, {0, 3, 5, 8}]
    cap = 2

    def allowed(es):
        return all(len(g.intersection(es)) <= cap for g in groups)

    counts = Counter(boundary(arcs, a) for size in range(10)
                     for a in combinations(sorted(edges), size) if allowed(a))
    worst = max(counts.values())
    records, orderings = defaultdict(set), defaultdict(list)
    colored = 0
    for tour in walks:
        pieces = [tour[j:j + 2] for j in range(0, len(tour), 2)]
        good = 0
        for coloring in product(range(3), repeat=len(pieces)):
            sets = [set() for _ in range(3)]
            for c, piece in zip(coloring, pieces):
                sets[c].update(piece)
            if not all(map(allowed, sets)):
                continue
            good += 1
            record = tuple((c, arcs[part[0]][0], arcs[part[-1]][1], len(part))
                           for c, part in zip(coloring, pieces))
            for c, es in enumerate(sets):
                assert boundary(arcs, es) == reduce(
                    xor, ((1 << u) ^ (1 << v) for a, u, v, _ in record if c == a), 0)
            key = tuple(tuple(sorted(es)) for es in sets)
            records[record].add(key)
            orders = []
            for reverse in (False, True):
                queues = defaultdict(list)
                for part, c in zip(pieces, coloring):
                    for e in part:
                        queues[c, arcs[e][int(reverse)]].append(e)
                if reverse:
                    for queue in queues.values():
                        queue.reverse()
                assert replay(record, arcs, queues, reverse) == tour
                orders.append(prod(factorial(len(seq)) for seq in queues.values()))
            orderings[record, key].append(min(orders))
        assert good
        colored += good

    assert all(len(group) <= worst ** 3 for group in records.values())
    for (_, key), multiplicity in orderings.items():
        assert len(multiplicity) <= min(multiplicity)
        # Designate a low-degree endpoint, including repeated visits and loops.
        designated, factor, r = [], 1, 1
        for es in key:
            degree = Counter(x for e in es for x in arcs[e])
            tail = Counter(arcs[e][0] for e in es)
            head = Counter(arcs[e][1] for e in es)
            factor *= prod(tail[arcs[e][0]] * head[arcs[e][1]] for e in es)
            remaining = set(es)
            while remaining:
                cur = Counter(x for e in remaining for x in arcs[e])
                u = min(cur, key=cur.get)
                r = max(r, (cur[u] + 1) // 2)
                affected = {e for e in remaining if u in arcs[e]}
                designated += [degree[u]] * len(affected)
                remaining -= affected
        assert sum(designated) <= 4 * r * len(arcs)
        w = 23
        assert len(multiplicity) ** 2 <= factor <= (4 * r * w) ** len(arcs)
    print("tours, colored, records, largest fiber, max order multiplicity",
          len(walks), colored, len(records), worst, max(map(len, orderings.values())))


if __name__ == "__main__":
    assert __debug__
    probabilities()
    small_graphs()
    toy_decision()
    colored_tours()
