"""Finite checks of the projection construction, with assertions enabled."""

from collections import Counter
from functools import cache
from itertools import product
from math import comb, isqrt


def walk_counts():
    # Unnormalized counts of parity vectors after j independent draws.
    comparisons = 0
    for v in range(2, 10):
        count = [1] + [0] * ((1 << v) - 1)
        returns = {}
        for j in range(1, 41):
            count = [sum(count[x ^ (1 << i)] for i in range(v)) for x in range(1 << v)]
            assert sum(count) == v ** j
            if j % 2 == 0:
                r = j // 2
                returns[r] = count[0]
                assert count[0] <= (2 * r * v) ** r
            peak = max(count)
            for r, zero in returns.items():
                assert peak <= zero * v ** (j - 2 * r)
                comparisons += 1
    print("shifted peak comparisons", comparisons)


def incidence_counts():
    # Each of four labeled bits has an ordered pair of endpoints.
    # Include loops, parallel edges and all word weights.
    v, size, k = 3, 4, 3
    live = (0, 3, 4, 7, 11, 12, 15)
    totals, graphs, passing = Counter(), 0, 0
    for slots in product(range(v), repeat=2 * size):
        graph = tuple((1 << i) ^ (1 << j) for i, j in zip(slots[::2], slots[1::2]))
        graphs += 1
        out = [0]
        for col in graph:
            out += [z ^ col for z in out]
        even = [w for w, z in enumerate(out) if not z]
        totals.update(w.bit_count() for w in even)
        if any((x ^ y).bit_count() >= k and out[x] == out[y] for x in live for y in live):
            continue
        passing += 1
        short = sum(w.bit_count() < k for w in even)
        assert max(Counter(out[w] for w in live).values()) <= short
    assert 0 < passing < graphs
    for j, total in totals.items():
        # Sum over all v^(2B) graphs, avoiding any rounding.
        assert total * v ** j <= graphs * comb(size, j) * (2 * j) ** j
    print("incidence graphs and graphs with no distant live collision", graphs, passing)


def counts_at_scale():
    # Exact integer comparisons with one block schedule, without allocating N bits.
    tested = 0
    ratios = []
    for n in (16384, 16385, 32769, 65536, 262143, 1048576):
        log_up = (n - 1).bit_length()
        s = n * n
        B = 1 << (n ** 4 * log_up - 1).bit_length()
        k = 512 * (s // 32)
        a = isqrt((B * B - 1) // n) + 1
        w = 6 * s * log_up + 2
        g = 1 << ((n.bit_length() - 1) // 2)
        r = 1 << ((n * n).bit_length() - 1)
        assert (s + 1) * (2 * (n + s).bit_length() + 3) < 6 * s * (n.bit_length() - 1)
        assert 15 * s <= k <= 16 * s and 4 * k * n <= a
        ratios.append(round(2 * w / (s * g), 4))
        assert 2 * w <= 2 * s * g
        for D in range(2, isqrt(n) + 1):
            v = (B + D - 1) // D
            # Upper rounding for log(8D), log n and the nonleaf widths.
            b = k * (8 * D - 1).bit_length() + 2
            assert 2 * k * n <= v and 48 * v * k < a * a
            assert v <= 2 * B // D
            assert g * (a + b + 1) <= 2 * B and r * w <= 8 * B
            tested += 1
    print("scale checks and rounded ratios for the merge bound per block to s", tested, ratios)


# A small relation for the exactness check. The first pair must be two
# distinct live words and the second pair must repeat that ordered pair.
LIVE = (0, 3, 4, 7, 11, 12, 15)
PAIRS = {(x, y): j + 1 for j, (x, y) in enumerate(
    (item for item in product(LIVE, repeat=2) if item[0] != item[1]))}
EDGES = ((0, 1), (0, 1), (1, 2), (3, 3))
BINS = ((0, 1, 2, 3), (3, 2, 0, 1), (0, 1, 1, 2),
        (0, 1, 2, 3), (0, 1, 2, 3), (0, 1, 2, 3))


def digits(x, n):
    return tuple((x >> i) & 1 for i in range(n))


def number(data):
    return sum(x << i for i, x in enumerate(data))


def transform(x, slots):
    y = 0
    for bit, row in zip(digits(x, len(slots)), slots):
        for slot in row:
            y ^= bit << slot
    return y


@cache
def message(x):
    r = transform(x, EDGES)
    fiber = [y for y in LIVE if transform(y, EDGES) == r]
    ordinal = fiber.index(x) if x in LIVE else 0
    assert ordinal < 4
    return digits(transform(r, BINS), 4) + (int(x in LIVE),) + digits(ordinal, 2)


DECODER = {message(x): x for x in LIVE}


@cache
def answer(pins):
    # Every answer reads a five-bit mode/digit name on physical constant pins.
    q, data = number(pins[:5]), pins[5:]
    if q < 12:
        return message(number(data))[4 + q % 3]
    if q < 24:
        key = (DECODER.get(data[:7]), DECODER.get(data[7:]))
        return (PAIRS.get(key, 0) >> (q % 6)) & 1
    assert q == 24
    return int(1 <= number(data[:6]) == number(data[6:]) <= len(PAIRS))


def circuit_check():
    assert len(DECODER) == len(LIVE)
    for x in range(16):
        assert DECODER.get(message(x)) == (x if x in LIVE else None)
    # Dropping the flag or the ordinal admits specific false matches.
    assert message(8)[:4] + message(8)[5:] == message(0)[:4] + message(0)[5:]
    assert message(3)[:5] == message(0)[:5]
    assert transform(1, EDGES) != transform(0, EDGES) and message(1)[:4] == message(0)[:4]
    assert 8 not in LIVE and 1 not in LIVE

    # Gate identifiers specify physical vertices. No common XOR subtrees.
    nodes = [("raw", ()) for _ in range(16)]

    def gate(kind, pins=()):
        idx = len(nodes)
        assert all(p < idx for p in pins)
        nodes.append((kind, tuple(pins)))
        return idx

    constants = (gate("zero"), gate("one"))

    def query(q, data):
        return gate("query", [constants[i] for i in digits(q, 5)] + list(data))

    def parities(inputs, slots, count):
        bins = [[] for _ in range(count)]
        for x, row in zip(inputs, slots, strict=True):
            for j, multiplicity in Counter(row).items():
                if multiplicity % 2:
                    bins[j].append(x)
        outputs = []
        for bucket in bins:
            y = bucket[0] if bucket else constants[0]
            for x in bucket[1:]:
                y = gate("xor", (y, x))
            outputs.append(y)
        return outputs

    lists, parents = [], []
    for i in range(4):
        raw = range(4 * i, 4 * i + 4)
        residue = parities(raw, EDGES, 6)
        compressed = parities(residue, BINS, 4)
        lists.append(compressed + [query(3 * i + j, raw) for j in range(3)])
    for i in range(2):
        pins = lists[2 * i] + lists[2 * i + 1]
        parents.extend(query(12 + 6 * i + j, pins) for j in range(6))
    root = query(24, parents)

    def ancestors(wires, sever):
        result = set(wires)
        for v in reversed(range(len(nodes))):
            kind, inputs = nodes[v]
            if v in result and not (sever and kind == "query"):
                result.update(inputs)
        return result

    for block, wires in enumerate(lists):
        assert ancestors(wires, False) & set(range(16)) == set(range(4 * block, 4 * block + 4))
    retained = ancestors([v for row in lists for v in row], True)
    ordinary = {"xor", "zero", "one"}
    uses = Counter(p for v in retained if nodes[v][0] in ordinary for p in nodes[v][1])
    charges = sum(n for p, n in uses.items()
                  if nodes[p][0] == "query" or (nodes[p][0] in ordinary and n >= 2))
    assert uses[constants[0]] == 48 and charges == 80 <= 4 * 4 * 6
    assert all(nodes[p][0] != "query" for p in uses)
    depth = []
    for kind, pins in nodes:
        depth.append(int(kind == "query") + max((depth[p] for p in pins), default=0))
    qs = [len(pins) for kind, pins in nodes if kind == "query"]
    charge = (sum(kind in ordinary for kind, _ in nodes), sum(map(len, lists)),
              len(qs), max(qs), depth[root], sum(qs), charges)
    assert charge == (86, 28, 25, 19, 3, 353, 80)
    print("ordinary gates, width, queries, arity, nesting, query pins, charged ordinary pins", charge)

    outcomes = Counter()
    for words in product(range(16), repeat=4):
        vals = [b for x in words for b in digits(x, 4)]
        for kind, pins in nodes[16:]:
            if kind == "xor":
                vals.append(vals[pins[0]] ^ vals[pins[1]])
            elif kind == "query":
                vals.append(answer(tuple(vals[p] for p in pins)))
            else:
                vals.append(int(kind == "one"))
        for x, wires in zip(words, lists):
            assert tuple(vals[v] for v in wires) == message(x)
        if not all(x in LIVE for x in words):
            reason = "absent"
        elif words[:2] not in PAIRS or words[2:] not in PAIRS:
            reason = "siblings"
        elif words[:2] != words[2:]:
            reason = "root"
        else:
            reason = "accepted"
        assert vals[root] == (reason == "accepted")
        outcomes[reason] += 1
    assert sum(outcomes.values()) == 65536 and outcomes["accepted"] == 42
    print("toy words by first failure or acceptance", sorted(outcomes.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    walk_counts()
    incidence_counts()
    counts_at_scale()
    circuit_check()
