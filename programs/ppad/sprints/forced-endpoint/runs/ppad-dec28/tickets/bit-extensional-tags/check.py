"""Finite tests on labelled word sets with completely explicit pick tables.
The simulated membership interface enumerates small sets for testing only.
"""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def masks(m):
    # A mask contains the words where it returns one.
    return tuple(tuple(frozenset(w for w in range(2**m) if (w >> i) & 1 == c)
                       for c in (0, 1)) for i in range(m))


def scan(parts, ask, base, ordinary=None):
    """Decode from the coordinate experiments in the linear version."""
    bits = [tuple(ask(side) != base for side in p) for p in parts]
    result = set()

    def read(side, background=frozenset()):
        return sum(1 << i for i, (_, ones) in enumerate(parts)
                   if ask(background | (side & ones)) != base)

    both = next((i for i, pair in enumerate(bits) if all(pair)), None)
    if both is not None:
        for side in parts[both]:
            result.add(read(side))
    else:
        changing = [side for pair, pair_bits in zip(parts, bits)
                    for side, changed in zip(pair, pair_bits) if changed]
        if changing:
            result.add(read(frozenset.intersection(*changing)))
    if ordinary is not None and ordinary != base:
        split = next((i for i, pair in enumerate(bits) if not any(pair)), None)
        if split is not None:
            zero, one = parts[split]
            result.add(read(one, zero))
    return result


def check_masks():
    ordinary = doubled = 0
    m = 3
    parts = masks(m)
    for y, z in permutations(range(2**m), 2):
        for table in product((0, 1), repeat=4):
            def ask(side):
                return table[int(y in side) + 2*int(z in side)]
            result = scan(parts, ask, table[0], table[3])
            if table[0] != table[3]:
                assert {y, z} & result
            ordinary += 1
        for base, a, b in product((0, 1), repeat=3):
            # Repeat answers on 0 or 1 companion. With two companions
            # allow different answers even to identical descriptions.
            for noise in product((0, 1), repeat=m):
                stream = iter(noise)

                def ask(side):
                    if y in side and z in side:
                        return next(stream, 0)
                    return a if y in side else b if z in side else base

                result = scan(parts, ask, base)
                assert a == base or y in result
                assert b == base or z in result
                doubled += 1
    return ordinary, doubled


def tail(mark, target):
    a, b, d = mark
    _, s, t = target
    return {(0, 0): b + d - 1, (0, 1): 1 - 2*a,
            (1, 0): 0, (1, 1): 1 - b - d}[s, t]


def view(x, edges):
    return {x}.union(edges[x], *(edges[y] for y in edges[x]))


def local(x, edges, marks):
    seen = view(x, edges)
    if len(seen) == 1:
        return 1
    if len(seen) == 2:
        y, = edges[x]
        return 0 if x in edges[y] else tail(marks[x], marks[y])
    return 0


def score(x, edges, marks):
    seen = view(x, edges)
    if len(seen) < 3:
        return local(x, edges, marks)
    if len(seen) > 3 or any(edges[u] - seen for u in seen):
        return 0
    first = min(u for u in seen if view(u, edges) == seen)
    if first != x:
        return 0
    residual = 1 - sum(local(u, edges, marks) for u in seen)
    return max(-1, min(1, residual))


def check_graphs():
    words = range(3)
    ordered = tuple(permutations(words, 2))
    counts = Counter()
    for flags in product((0, 1), repeat=6):
        edges = {x: {y for (u, y), b in zip(ordered, flags) if b and u == x}
                 for x in words}
        for winner in words:
            for bits in product((0, 1), repeat=6):
                marks = {x: (int(x == winner), bits[x], bits[x+3]) for x in words}
                if any(not edges[x] and marks[x][0] != marks[x][1] for x in words):
                    continue
                if any(marks[x][1] + marks[y][2] != 1 for x, y in ordered
                       if x not in edges[y] and y not in edges[x]):
                    continue
                scores = tuple(score(x, edges, marks) for x in words)
                assert sum(scores) == 1 and set(scores) <= {-1, 0, 1}
                counts[sum(len(view(x, edges)) == 3 for x in words)] += 1
    return dict(sorted(counts.items()))


def tags(sign, result):
    change = result - sign
    passing = [sign] + ([1] if change > 0 else [-1])*abs(change)
    assert 1 <= len(passing) <= 3 and passing[0] == sign and sum(passing) == result
    return passing


def simulate(x, words, parts, choose):
    """Start at one given word and price all queries, including repeated ones."""
    if x not in words:
        return None, {}, 0
    edges, marks = {}, {}
    reads = 0

    def observe(u):
        if u in edges:
            return
        found = set()

        def test(side, own, other):
            nonlocal reads
            block = frozenset(2*u + i for i in range(own)) | frozenset(
                2*v + j for v in words & side if u != v for j in range(other))
            chosen = choose(block)
            assert chosen <= block and (len(block) != 3 or len(chosen) == 1)
            reads += own
            return int(any(2*u + i in chosen for i in range(own)))

        a = test(words, 1, 1)
        b = test(frozenset(), 1, 1)
        d = test(frozenset(), 2, 1)
        marks[u] = (a, b, d)
        for i, j in ((1, 1), (1, 2), (2, 1)):
            found.update(scan(parts, lambda side: test(side, i, j),
                              b if i == 1 else d, a if i == j else None))
        assert len(found) <= 7
        edges[u] = set(sorted((found & words) - {u})[:2])

    observe(x)
    for y in sorted(edges[x]):
        observe(y)
    seen = view(x, edges)
    if len(seen) <= 3:
        for y in sorted(seen):
            observe(y)
    assert len(edges) <= 3 and reads <= 3 * (17*len(parts) + 4)
    return score(x, edges, marks), edges, reads


def controls():
    # b = 0, d = 1 throughout. All doubled predicates select a copy
    # of the repeated word. Only 0 discovers 2 in the ordinary family.
    words = frozenset(range(3))

    def picks(block):
        if block in (frozenset({0, 2, 4}), frozenset({0, 4})):
            return {0}
        odd = {v for v in block if v % 2 == 1}
        return {min(block)} if len(block) == 3 and len(odd) != 1 else odd

    got = [simulate(x, words, masks(2), picks) for x in sorted(words)]
    assert [s for s, _, _ in got] == [-1, 1, 1]
    assert [e[x] for x, (_, e, _) in enumerate(got)] == [{2}, set(), set()]
    # Changing the description can break the no-edge implication.
    # Each description with a single known member can assign the
    # required winner to a different position among the hidden ones.
    same_set = frozenset({0, 2, 3})
    probes = [(frozenset({0}), {2}), (frozenset({2, 3}), {0})]
    assert all(len(pick) == 1 and pick <= same_set and not part & pick
               for part, pick in probes)
    return tuple(s for s, _, _ in got)


def dense_labels():
    # Encode two nonempty label classes as one word set. Everything is
    # free except projection, label, retention and the pre-cancellation cap.
    words = frozenset(range(32))
    parts = masks(5)

    def choose(block):
        if len(block) == 3:
            return {sorted(block)[1]}
        return block if len(block) >= 4 else set()

    accepted = []
    for x in sorted(words):
        label = x & 1
        sign = 1 if x & 2 else -1
        result, _, _ = simulate(x, words, parts, choose)
        passing = tags(sign, result)
        accepted.extend((x, label, k, value) for k, value in enumerate(passing))
    assert all(x in words and label == x & 1 for x, label, _, _ in accepted)
    assert {label for _, label, _, _ in accepted} == {0, 1}
    counts = Counter(x for x, *_ in accepted)
    assert all(1 <= counts[x] <= 3 for x in words)
    assert len({(x, k) for x, _, k, _ in accepted}) == len(accepted)
    return len(accepted), max(counts.values())


def explicit():
    counts = Counter()
    max_reads = 0
    for m in range(4):
        space = frozenset(range(2**m))
        parts = masks(m)
        for seed in range(6):
            rng = Random(29*seed + m)
            table = {}

            def choose(block):
                if block not in table:
                    order = sorted(block)
                    if len(block) == 3:
                        table[block] = {rng.choice(order)}
                    elif not block or seed == 0:
                        table[block] = set()
                    elif seed == 1:
                        table[block] = {order[0]} if len(block) < 3 else block
                    elif seed == 2:
                        # Relax even the at-most-one rule on doubletons.
                        table[block] = block
                    else:
                        table[block] = ({rng.choice(order)} if rng.randrange(2)
                                        else set())
                return table[block]

            for k in range(len(space) + 1):
                for subset in combinations(sorted(space), k):
                    words = frozenset(subset)
                    weight = 0
                    for x in space:
                        s, _, reads = simulate(x, words, parts, choose)
                        if x not in words:
                            assert s is None and not reads
                            counts["rejected"] += 1
                            continue
                        max_reads = max(max_reads, reads)
                        for sign in (1, -1):
                            tags(sign, s)
                        weight += s
                        counts["real"] += 1
                    if k in (1, 3):
                        assert weight == 1
                    counts["sets"] += 1
    return dict(counts), max_reads


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions")
    print("ordinary masks, noisy doubled masks", check_masks())
    print("admissible graphs by number of full observers", check_graphs())
    print("one-edge scores", controls())
    print("dense total and maximum passing slots", dense_labels())
    print("sets and probes, peak reads", explicit())
