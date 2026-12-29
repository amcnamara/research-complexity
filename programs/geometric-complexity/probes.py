"""Finite checks for PROBES.md. No claim about the topology follows from these."""
from collections import Counter
from itertools import combinations, permutations, product


ONE = tuple(range(5))


def mul(a, b):
    return tuple(a[i] for i in b)


def power(a, k):
    if k < 0:
        return power(tuple(a.index(i) for i in ONE), -k)
    result = ONE
    for _ in range(k):
        result = mul(result, a)
    return result


def subgroup(a, b):
    seen = {ONE}
    todo = [ONE]
    while todo:
        g = todo.pop()
        for h in (a, b):
            t = mul(g, h)
            if t not in seen:
                todo.append(t)
                seen.add(t)
    return seen


def trace_bit(g):
    moved = sum(i != x for i, x in enumerate(g))
    assert moved in (0, 4)
    return moved // 4


def cap_table():
    group = [g for g in permutations(ONE)
             if sum(i > j for i, j in combinations(g, 2)) % 2 == 0]
    caps = {m: Counter() for m in group if m != ONE and power(m, 2) == ONE}
    assert len(group) == 60 and len(caps) == 15
    for a, b in product(group, repeat=2):
        if power(a, 3) != power(b, 5):
            continue
        m = mul(power(a, -1), power(b, 2))
        if m in caps:
            longitude = mul(power(a, 3), power(m, -15))
            caps[m][longitude, len(subgroup(a, b))] += 1
    for m, counts in caps.items():
        assert counts == {(ONE, 2): 1, (m, 60): 8}
    return caps


def responses(caps, n):
    counts = Counter()
    for m, table in caps.items():
        for choice in product(table, repeat=n + 1):
            longitude, multiplicity = ONE, 1
            for g, size in choice:
                longitude = mul(longitude, g)
                multiplicity *= table[g, size]
            if mul(m, power(longitude, 15)) != ONE:
                continue
            assert any(size == 60 for _, size in choice)
            words = [g for g, _ in choice[:-1]]
            x = tuple(map(trace_bit, words))
            z = tuple((trace_bit(a) + trace_bit(b) - trace_bit(mul(a, power(b, -1)))) / 2
                      for a, b in combinations(words, 2))
            assert z == tuple(i * j for i, j in combinations(x, 2))
            counts[x, z] += multiplicity
    assert len(counts) == 2**n
    for (x, _), count in counts.items():
        w = sum(x) + (1 - sum(x) % 2)
        assert count == 15 * 8**w == 120 * 8**(w - 1)
    return counts


def graph_faces(points, n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        active = [i for i in range(len(pairs)) if mask >> i & 1]
        values = {x: -sum(z[i] for i in active) for x, z in points}
        best = max(values.values())
        face = {x for x, score in values.items() if score == best}
        edges = [pairs[i] for i in active]
        independent = {x for x in product((0, 1), repeat=n)
                       if all(not (x[i] and x[j]) for i, j in edges)}
        assert best == 0 and face == independent
    return 1 << len(pairs)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    caps = cap_table()
    graphs = vectors = 0
    for n in range(1, 8):
        points = responses(caps, n)
        vectors += len(points)
        if n <= 5:
            graphs += graph_faces(points, n)
    print(f"{len(caps)} cap tables, {vectors} vectors through n=7, "
          f"{graphs} labeled graph faces through n=5")
