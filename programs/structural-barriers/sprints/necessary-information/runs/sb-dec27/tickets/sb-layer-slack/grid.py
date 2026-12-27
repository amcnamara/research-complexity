"""Small adversarial checks on the grid and exit argument in proof.md."""

from collections import Counter, defaultdict
from itertools import product
from random import Random


def diagram(n, seed):
    """Merge freely at common read sets. These controls need not be correct."""
    rng = Random(seed)
    length = 2*n + 2**n
    root = (0, 0)
    nodes = [root]
    gates = {}
    while nodes:
        mask, tag = v = nodes.pop()
        if v in gates:
            continue
        free = [j for j in range(length) if not mask >> j & 1]
        if not free:
            gates[v] = tag
            continue
        a = rng.choice(free)
        children = [(mask | (1 << a), rng.randrange(2)) for _ in range(2)]
        gates[v] = a, children
        nodes.extend(children)
    return root, gates


def inspect(n, seed):
    h, length, step = 2**n, 2*n + 2**n, 2**(n//2)
    ids, tables = range(h), range(1 << h)
    root, gates = diagram(n, seed)
    stats = Counter(graphs=1, vertices=len(gates))

    def rank(v):
        return v[0].bit_count()

    def data(v):
        return rank(v) < length and gates[v][0] < h

    def trace(v, i, x):
        while rank(v) < length:
            yield v
            a, edges = gates[v]
            bit = x >> a if a < h else i >> ((a-h) % n)
            v = edges[bit & 1]
        yield v

    def leave(v, x):
        return next(w for w in trace(v, 0, x) if not data(w))

    paths = {(x, i): tuple(trace(root, i, x)) for x, i in product(tables, ids)}
    phase = min(range(step), key=lambda r: sum(
        data(v) and rank(v) % step == r for v in gates))
    grid = {v for v in gates if data(v) and rank(v) % step == phase}
    assert len(grid)*step <= len(gates)
    for x in tables:
        first = defaultdict(set)
        intended = defaultdict(set)
        early = set()
        value = {}
        for i in ids:
            path = paths[x, i]
            assert [rank(u) for u in path] == list(range(length+1))
            value[i] = gates[path[-1]]
            wires = [gates[u][0] for u in path[:-1]]
            assert sorted(wires) == list(range(length))
            p = wires.index(i)
            # Compute actual runs directly, without using exit read sets.
            s = 0
            while s < length:
                if not data(path[s]):
                    s += 1
                    continue
                end = s+1
                while end < length and data(path[end]):
                    end += 1
                q = s + (phase-s) % step
                if q < end:
                    first[path[q]].add(i)
                if s <= p < end:
                    if q <= p:
                        intended[path[q]].add(i)
                    else:
                        assert p-s < step
                        early.add(i)
                s = end
        assert len(early) + sum(map(len, intended.values())) == h
        stats["early"] += len(early)
        stats["grid"] += h - len(early)
        for v, reached in first.items():
            w = leave(v, x)
            D = w[0] & ~v[0]
            assert 0 < D < 1 << h
            target = {i for i in reached if D >> i & 1}
            assert target == intended[v]
            if not target:
                continue
            predicted = {i: value[i] for i in target}
            # Hold w fixed as a menu entry. The selected exit may change.
            flip = D
            while flip:
                y = x ^ flip
                stats["masks"] += 1
                stats["changed"] += int(leave(v, y) != w)
                guesses = {}
                for i in ids:
                    if D >> i & 1:
                        prefix = paths[y, i][:rank(v)+1]
                        if prefix[-1] != v:
                            continue
                        # Previous grid lies exactly one step back.
                        if len(prefix) > step and all(data(a) for a in prefix[-step-1:]):
                            continue
                        guesses[i] = gates[tuple(trace(w, i, y))[-1]]
                assert guesses == predicted
                flip = (flip-1) & D
    return stats


def main():
    stats = Counter()
    for n, count in [(2, 32), (3, 12)]:
        for seed in range(count):
            stats.update(inspect(n, 2017*seed + n))
    assert stats["changed"] > 0 and min(stats["early"], stats["grid"]) > 0
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
