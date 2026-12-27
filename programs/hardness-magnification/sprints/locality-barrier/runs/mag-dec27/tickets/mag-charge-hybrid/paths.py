"""Finite checks for signed binary DAGs. No external packages or data."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(271227)
stats = Counter()


def best_matching(raws, gates):
    """Maximum cardinality, then minimum topological sum."""
    choices = [[None] + [g for g in gates if i in gates[g]] for i in raws]
    best = None
    for match in product(*choices):
        real = [g for g in match if g is not None]
        if len(real) == len(set(real)):
            key = (-len(real), sum(real))
            if best is None or key < best:
                best = key
                result = {g: i for i, g in zip(raws, match) if g is not None}
    return result


def forward(start, pins, avoid=()):
    visit = set(start) - set(avoid)
    for g, inputs in pins.items():
        if g not in avoid and visit.intersection(inputs):
            visit.add(g)
    return visit


def trial(n, q, gates, signs, outputs):
    """All gates are AND of signed inputs. A pin's sign is its forcing bit."""
    stats["graphs"] += 1
    order = list(gates)
    uses = {i: [g for g in order if i in gates[g]] for i in range(n + q + len(gates))}

    def eligible(i):
        if len(uses[i]) != 2:
            return len(uses[i]) < 2
        u, v = uses[i]
        return (signs[u][i] == signs[v][i] or
                not (set(uses[u]) - {v}) or not (set(uses[v]) - {u}))

    raw = [i for i in range(n) if eligible(i)]
    if len(raw) < 2:
        return
    ctl = best_matching(raw, gates)
    matched = {v: g for g, v in ctl.items()}
    kept = {g: (ctl[g],) if g in ctl else gates[g] for g in order}
    tails = {g: next(z for z in gates[g] if z != i) for g, i in ctl.items()}

    def ev(z):
        data = list(z)
        for g in order:
            a, b = gates[g]
            data.append((data[a] ^ signs[g][a]) & (data[b] ^ signs[g][b]))
        return data

    # Check laminarity using both vertex and removed-pin labels.
    for i in raw:
        full = forward({i}, kept)
        labels = list(full) + [z for z in tails.values() if z in full]
        family = []
        for v in full:
            bypass = forward({i}, kept, {v})
            dom = {j for j, u in enumerate(labels) if u not in bypass}
            assert all(not dom & t or dom <= t or t <= dom for t in family)
            family.append(dom)
        stats["families"] += 1

    def paths(i):
        # All directed paths in the retained DAG, saturated at two.
        found = {i: [(i,)]}
        for g in order:
            found[g] = [(p + (g,)) for u in kept[g] for p in found.get(u, [])][:2]
        return found

    paths_from = {i: paths(i) for i in raw}
    for x, y in combinations(sorted(raw, key=lambda i: matched.get(i, -1)), 2):
        gx, gy = matched.get(x), matched.get(y)
        for v in order:
            px, py = paths_from[x][v], paths_from[y][v]
            if len(px) != 1 or len(py) != 1 or px[0][-2] == py[0][-2]:
                continue
            arm, other = px[0], py[0]
            away = forward({x, y}, kept, {v})
            if away.intersection(outputs):
                continue
            escapes = [g for g in tails if tails[g] in away]
            forced = [g for g in escapes if ctl[g] not in (x, y)]
            controls = {ctl[g]: signs[g][ctl[g]] for g in forced}
            # Strong form of restart, deleting all forced gates.
            opened = forward({x, y}, gates, set(forced) | {v})
            assert not opened.intersection(outputs)
            stats["pairs"] += 1
            if forced:
                stats["external"] += 1
            if any(ctl[g] in (x, y) for g in escapes):
                stats["internal"] += 1
            if gx in arm and tails[gx] == y:
                assert gy in other and signs[gx][y] == signs[gy][y]
                bx, by = 0, signs[gx][y]
                stats["early_cross"] += 1
            else:
                # Pass the signed path into the forcing value of the merger.
                bx = 0
                for u, w in zip(arm, arm[1:]):
                    bx ^= signs[w][u]
                by = signs[gy][y] if gy in other else 0
                if gy in other and tails[gy] in forward({x}, kept, {v}):
                    stats["later_cross"] += 1
            answers = set()
            for z in product(range(2), repeat=n + q):
                if z[x] != bx or z[y] != by or any(z[i] != b for i, b in controls.items()):
                    continue
                tables = []
                for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
                    addr = list(z)
                    addr[x] ^= a
                    addr[y] ^= b
                    tables.append(ev(addr))
                base = tables[0][v]
                mask = tuple(t[v] == base for t in tables[1:3])
                assert any(mask), (x, y, v, ctl, gates, signs, z)
                if sum(mask) == 1:
                    answers.add(mask)
                for t, u in combinations(tables, 2):
                    if t[v] == u[v]:
                        assert all(t[o] == u[o] for o in outputs)
                stats["contexts"] += 1
            if len(answers) > 1:
                stats["switching"] += 1


def run():
    # Enumerate signs on direct crossing, one-way crossing, shared controls
    # and paths to side terminals. Then vary the graph.
    for edges, outs in [
        ([(0, 1), (0, 1), (4, 5)], [6]),
        ([(0, 2), (1, 4), (4, 5)], [6]),
        ([(0, 3), (1, 3), (4, 5)], [6]),
        ([(0, 3), (1, 3), (4, 5), (2, 4), (6, 7)], [7, 8]),
    ]:
        gates = dict(enumerate(edges, start=4))
        for bits in product(range(2), repeat=2 * len(edges)):
            signs = {g: dict(zip(ab, bits[2*i:2*i+2])) for i, (g, ab) in enumerate(gates.items())}
            trial(3, 1, gates, signs, outs)
    for _ in range(9000):
        n, q = rng.randrange(3, 6), rng.randrange(1, 3)
        gates = {g: tuple(rng.sample(range(g), 2))
                 for g in range(n + q, n + q + rng.randrange(3, 3*n))}
        signs = {g: {p: rng.randrange(2) for p in ab} for g, ab in gates.items()}
        outs = [max(gates)]
        if rng.randrange(2):
            outs.append(rng.randrange(max(gates)))
        trial(n, q, gates, signs, outs)
    # Without the opposite-forcing reduction the antipodal example is XOR.
    f = lambda x, y: (x and not y) or (y and not x)
    assert all(f(x, y) != f(1-x, y) and f(x, y) != f(x, 1-y)
               for x, y in product(range(2), repeat=2))
    # Individual invisibility alone cannot be used as simultaneous invisibility.
    # The first pair gives a OR b. That reading chooses the sole transmitted
    # member of the second pair.
    observe = lambda a, b, c, d: (a | b, c if a | b else d)
    assert observe(0, 0, 0, 0) == observe(0, 0, 1, 0)
    assert observe(1, 0, 0, 0) != observe(1, 0, 1, 0)
    assert min(stats[k] for k in ("early_cross", "later_cross", "external", "switching")) > 0
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    run()
