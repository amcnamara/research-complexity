"""Exercise the two block schedules with scaled batches on labelled stars.

This tests implications at finite sizes. It does not test the large-v
probability estimates or construct the packing records in mixed.md.
"""

from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def mask(vs):
    return sum(1 << x for x in vs)


def test(row, shapes):
    # Weighted sum of cutoffs. A count t stands for the sum of all its
    # unit-weight indicators [t >= j]. The second degree has weights 0..3.
    a, b, c, k = shapes
    s = (row & a).bit_count()
    t = (row & b).bit_count() + 2 * (row & c).bit_count()
    return 1000 * s + t + 4 * (t >= k) + 7 * (s >= 12)


def play(v, noisy, seed, totals):
    rng = Random(seed)
    h = (v + 1) // 2
    t, m, b = h // 8, 4, 3
    ids = list(range(v))
    # Fix all nine tables before revealing the hidden core.
    tables = [[(rng.getrandbits(v) & rng.getrandbits(v) & rng.getrandbits(v),
                rng.getrandbits(v), rng.getrandbits(v), rng.randrange(v, 2 * v))
               for _ in ids] for _ in range(9)]
    rng.shuffle(ids)
    core, outside = ids[:h], ids[h:]
    u = len(outside)
    A, B = core[:4 * t], core[4 * t:8 * t]
    perm = {a: rng.sample(outside, u) for a in core}
    base = {a: rng.randrange((u + 3) // 4, 5 * u // 12 + 1)
            if noisy else u // 4 for a in core}
    level = dict.fromkeys(core, 0)
    if noisy:
        J = u // (12 * m)
        rounds, step = 2 * J, 4 * m + b
        want = comb(h, 2) + (comb(v, 2) - comb(h, 2)) // 3
    else:
        J = (u // 2 - u // 4) // m
        rounds, step = 2 * J - 1, 4 * m
        level.update(dict.fromkeys(B[:2 * t], 1))
        want = comb(h, 2) + h * (u // 4) + 2 * t * m
    assert J > 0

    graph = [0] * v

    def add(x, y):
        assert x != y and not graph[x] & (1 << y)
        graph[x] |= 1 << y
        graph[y] |= 1 << x

    def weight():
        return sum(x.bit_count() for x in graph) // 2

    def cross(a, j):
        return perm[a][:base[a] + m * j]

    for x, y in combinations(core, 2):
        add(x, y)
    for a in core:
        for y in cross(a, level[a]):
            add(a, y)
    # A bipartite outside gives a simple certificate for the noisy fixtures.
    reserve = [(x, y) for x in outside[:u // 2] for y in outside[u // 2:]]
    rng.shuffle(reserve)
    if noisy:
        for _ in range(want - weight()):
            add(*reserve.pop())
    assert weight() == want
    assert all(sum(z in cross(a, J) for a in core) <= h - 3 for z in outside)

    def advance(a):
        j = level[a]
        assert j < J
        for y in perm[a][base[a] + m * j:base[a] + m * (j + 1)]:
            add(a, y)
        level[a] += 1

    for block in range(rounds):
        active, other = (A, B) if block % 2 == 0 else (B, A)
        r = block // 2 if noisy else (block + 1) // 2
        assert {level[a] for a in active} == {r}
        first = noisy and block == 0
        if first:
            assert {level[a] for a in other} == {0}
        else:
            low = (block - int(noisy)) // 2
            assert Counter(level[a] for a in other) == {low: 2 * t, low + 1: 2 * t}
        for ell in range(t):
            offered = [a for a in active if level[a] == r]
            assert len(offered) == 4 * t - 2 * ell >= 2 * t + 2
            used = [a for a in other if not first and level[a] == low]
            if not first:
                assert len(used) == 2 * t - 2 * ell >= 2
            assert weight() == want
            mode = rng.choice(["omitted", "overshoot", "hit", "hit", "hit"])
            totals[mode] += 1
            old = graph.copy()
            if mode == "hit":
                # A specific true raw triangle term from the polynomial list.
                guard = rng.sample(offered, 3)
                next_row = {a: old[a] | mask(cross(a, r + 1)) for a in offered}
                pairs = list(combinations(offered, 2))
                live = set(pairs)
                chosen = set()
                # Pick tests adaptively, maximizing the exclusions so far.
                cuts = []
                for tab in tables:
                    pre = {a: test(old[a], tab[a]) for a in offered}
                    cuts.append({(x, y) for x, y in pairs
                                 if test(next_row[x] ^ (1 << y), tab[x]) < pre[x]
                                 or test(next_row[y] ^ (1 << x), tab[y]) < pre[y]})
                for _ in range(b):
                    j = max((j for j in range(len(tables)) if j not in chosen),
                            key=lambda j: len(cuts[j] & live))
                    chosen.add(j)
                    live -= cuts[j]
                totals["score exclusions"] += len(pairs) - len(live)
                live = [(x, y) for x, y in pairs if (x, y) in live
                        and not (x in guard and y in guard)]
                assert live
                x, y = rng.choice(live)
            else:
                x, y = rng.sample(offered, 2)

            advance(x)
            advance(y)
            if not first:
                for z in rng.sample(used, 2):
                    advance(z)
            if noisy:
                for _ in range(b + 2 * m * first):
                    add(*reserve.pop())
            want += step
            assert weight() == want
            assert all((f & g) == f for f, g in zip(old, graph))

            # Delete the selected edge for the heavier no. The outside
            # certificate rules out every alternative clique at all steps.
            graph[x] ^= 1 << y
            graph[y] ^= 1 << x
            assert weight() == want - 1
            assert all(old[i].bit_count() <= graph[i].bit_count() for i in ids)
            if mode == "hit":
                assert all(graph[a] & (1 << z) for a, z in combinations(guard, 2))
                for j in chosen:
                    for a in ids:
                        assert test(graph[a], tables[j][a]) >= test(old[a], tables[j][a])
                        totals["local comparisons"] += 1
                if noisy:
                    # Count distinct triangles gained at new cross edges
                    # using a single old core neighbor per triangle's other end.
                    # Each has only one new edge. This avoids double counting.
                    gain = 0
                    for a in core:
                        for z in outside:
                            if (graph[a] & ~old[a]) & (1 << z):
                                gain += (graph[a] & old[a] & old[z] & mask(core)).bit_count()
                    lost = (old[x] & old[y]).bit_count()
                    assert gain >= lost
                    totals["triangle payments"] += 1
            add(x, y)
    assert max(level.values()) == J


if __name__ == "__main__":
    for mode in [False, True]:
        counts = Counter()
        for order in [207, 208]:
            for run in range(3):
                play(order, mode, 100 * order + run, counts)
        print("noisy" if mode else "independent", dict(counts))
