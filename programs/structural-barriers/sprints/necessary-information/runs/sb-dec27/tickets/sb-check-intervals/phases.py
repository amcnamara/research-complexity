"""Finite tests for shifted address layers and histories that merge."""
from itertools import product
from math import comb


def schedule(delays):
    # Ten address reads and 32 increasing table reads, with three
    # table runs. The first two index bits choose the initial delay.
    # This graph records scheduling only, dropping all answer information.
    layers = [{0: (1, (0, 1))}, {s: (1, delays[2*s:2*s+2]) for s in (0, 1)}]
    live = set(delays)
    for t in range(2, 41):
        layer = {}
        for j in live:
            test = int(j != 0 and (2+j <= t < 8+j or t == 17+j))
            child = 0 if t+1 >= 18+j else j
            layer[j] = test, (child,)
        layers.append(layer)
        live = {s for _, dest in layer.values() for s in dest}
    assert live == {0}
    layers.append({0: (1, (0,))})
    return layers


def histories(layers):
    tail = [(0, ())]
    for t, layer in enumerate(layers):
        # Every merge has fixed wire consumption. The order within each
        # of the two kinds is fixed, but paths can choose the interleaving.
        counts = {}
        for s, pattern in tail:
            assert counts.setdefault(s, sum(pattern)) == sum(pattern)
        assert counts.keys() == layer.keys()
        tail = [(dest, pat+(layer[s][0],)) for s, pat in tail for dest in layer[s][1]]
    words = {pattern for _, pattern in tail}
    for word in words:
        assert len(word) == 42 and sum(word) == 10
        assert sum(x and not y for x, y in zip(word, word[1:])) == 3
        assert word[0] == word[-1] == 1
    return words


def slabs(layers, d, r):
    """For each start state return the charge and every reachable exit."""
    groups = {}
    for t, layer in enumerate(layers):
        groups.setdefault((t+d-r)//d, []).append(layer)
    result = []
    for label, group in groups.items():
        row = {}
        for s in group[0]:
            live = {(s, False)}
            for layer in group:
                live = {(y, flag or bool(layer[x][0]))
                        for x, flag in live for y in layer[x][1]}
            flags = {flag for _, flag in live}
            assert len(flags) == 1
            charged = flags.pop()
            assert charged or len(live) == 1
            row[s] = charged, {y for y, _ in live}
        result.append((label, row))
    return result


def count(rows, b, width):
    # Compare the cheapest-prefix tree to ALL attainable prefix counts.
    # Also record what would be lost by using a most expensive prefix.
    costs = {0: {0}}
    parent = {0: None}
    children, marked, hits, missed = {}, set(), set(), set()
    for depth, (label, row) in enumerate(rows):
        nxt, best = {}, {}
        for s, (tag, outs) in row.items():
            after = {c+tag for c in costs[s]}
            if min(after) <= b:
                v = (depth, s)
                children[v] = []
                if parent[s] is not None:
                    children[parent[s]].append(v)
                if tag:
                    marked.add(v)
                    hits.add(label)
                    if max(after) > b:
                        missed.add(v)
            for y in outs:
                nxt.setdefault(y, set()).update(after)
                option = min(after), (depth, s)
                best[y] = min(option, best.get(y, option))
        costs = nxt
        parent = {y: v for y, (c, v) in best.items()}
        assert all(best[y][0] == min(costs[y]) for y in best)
    # Number the children by decreasing last occupied level. Distinct
    # marked nodes have distinct sequences of child ranks from the root.
    last = {}
    for v in sorted(children, reverse=True):
        last[v] = max([v[0]] + [last[y] for y in children[v]])
        children[v].sort(key=lambda y: (-last[y], y))
    sequences = set()

    def visit(v, seq):
        assert sum(seq) < width
        if v in marked:
            assert len(seq) < b and seq not in sequences
            sequences.add(seq)
        else:
            assert len(children[v]) <= 1
        for j, y in enumerate(children[v]):
            visit(y, seq+(j,) if v in marked else seq)

    visit((0, 0), ())
    assert len(sequences) == len(marked) <= comb(width+b-1, b-1)
    return hits, bool(missed)


def split_control():
    # Two table runs and six address bits. A split can be offset
    # by two different blocks meeting the same slab.
    small = [{0, 1, j+2, j+3, j+4, 13} for j in (1, 3, 5)]
    shared = []
    for r in range(6):
        assert any(t-1 in a and t % 6 == r for a in small for t in a)
        if all(len({(t+6-r)//6 for t in a}) <= 3 for a in small):
            shared.append(r)
    assert shared
    print("Two-run control, shared shifts despite splits", shared)


def check():
    families = no_common = bad_prefix = peak = 0
    d, b = 10, 4
    for delays in product(range(9, 15), repeat=4):
        layers = schedule(delays)
        words = histories(layers)
        width = max(map(len, layers))
        active = {t for w in words for t, flag in enumerate(w) if flag}
        covered, eligible = set(), set()
        shared = False
        for r in range(d):
            hits, missed = count(slabs(layers, d, r), b, width)
            bad_prefix += missed
            passes = set()
            for w in words:
                touched = {(t+d-r)//d for t, flag in enumerate(w) if flag}
                if len(touched) <= b:
                    assert touched <= hits
                    passes.add(w)
            shared |= passes == words
            eligible |= passes
            covered.update(t for t in range(len(layers)) if (t+d-r)//d in hits)
        assert eligible == words and active <= covered
        assert len(covered) <= d*d*comb(width+b-1, b-1)
        if delays == (9, 14, 14, 9):
            assert not shared
        families += 1
        no_common += not shared
        peak = max(peak, len(active))
    assert no_common and bad_prefix
    print("Schedules, no shared phase, phases losing a marked state under worst prefix, peak times",
          families, no_common, bad_prefix, peak)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    split_control()
    check()
