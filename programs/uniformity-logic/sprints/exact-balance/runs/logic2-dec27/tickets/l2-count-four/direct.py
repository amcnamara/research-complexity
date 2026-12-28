"""Second check on every simple labelled subcubic graph through order eight.

Remove the largest label. Reinsert it with every neighbourhood, collecting
isomorphic results by canonical labelling and carrying the entire label count.
Here the two voting rules are evaluated via actual walk returns.
"""
from collections import Counter, defaultdict
from itertools import combinations

from difference import score


def canonical(g, cells):
    while True:
        block = {v: j for j, cell in enumerate(cells) for v in cell}
        refined = []
        for cell in cells:
            buckets = defaultdict(list)
            for v in cell:
                buckets[tuple(sorted(block[u] for u in g[v]))].append(v)
            refined.extend(buckets[k] for k in sorted(buckets))
        if len(refined) == len(cells):
            break
        cells = refined
    if len(cells) == len(g):
        return tuple(sum(1 << block[u] for u in g[cell[0]]) for cell in cells)
    _, i = min((len(cell), j) for j, cell in enumerate(cells) if len(cell) > 1)
    cell = cells[i]
    answers = []
    for j, v in enumerate(cell):
        # Exact twin transpositions preserve every cell.
        if any(g[u]-{v} == g[v]-{u} for u in cell[:j]):
            continue
        rest = [u for u in cell if u != v]
        answers.append(canonical(g, cells[:i]+[[v], rest]+cells[i+1:]))
    return min(answers)


def returns(g, r):
    if not g[r]:
        return True, True
    paths = [(r,)]
    for _ in range(3):
        paths.extend(p+(v,) for p in list(paths) if len(p) == _+1 for v in g[p[-1]])
    short = {p[-1] for p in paths if len(p) < 4}
    two = [p for p in paths if len(p) == 3]
    full = partial = False
    for p in paths:
        if len(p) != 4 or p[-1] in short:
            continue
        flags = []
        for y in g[p[-1]]:
            cycles = [p+(y,)+q[-2::-1] for q in two if q[-1] == y]
            # Free reduction including cancellations across the cut.
            # On a simple host a six-walk survives this truncation exactly
            # if a cyclic inverse pair occurs.
            def reduction(w):
                return any(w[i] == w[(i+2) % 6] for i in range(6))
            flags.append((bool(cycles), any(map(reduction, cycles))))
        full |= all(x[0] for x in flags)
        partial |= all(x[1] for x in flags)
    return full, partial


def replay():
    table = {(): ([], 1)}
    for v in range(8):
        nxt = {}
        for g, count in table.values():
            free = [x for x, row in enumerate(g) if len(row) < 3]
            for size in range(4):
                for chosen in combinations(free, size):
                    h = [row.copy() for row in g]+[set(chosen)]
                    for x in chosen:
                        h[x].add(v)
                    key = canonical(h, [list(range(v+1))])
                    nxt[key] = h, count+nxt.get(key, (None, 0))[1]
        table = nxt
        bins = Counter()
        for g, count in table.values():
            bits = [returns(g, r) for r in range(v+1)]
            assert bits == [score(g, r) for r in range(v+1)]
            bins[tuple(2*sum(col) == v+1 for col in zip(*bits))] += count
        print(v+1, "classes", len(table), "labelled", sum(bins.values()), "bins", dict(bins))
    assert bins[True, False] == 294840 and bins[False, True] == 107520


if __name__ == "__main__":
    replay()
