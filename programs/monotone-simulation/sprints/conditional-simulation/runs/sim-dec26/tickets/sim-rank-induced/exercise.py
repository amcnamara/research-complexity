"""Replay the direct scores, rows and available choices for bounded schedules."""
from collections import Counter
from math import comb

from fixture import Graph, add, induced, mask, remove
from local import check_observers, profile


def weight(g, pair, i):
    x, y = sorted(g.labels[j] for j in pair)
    return (x*(137+32*i)+y*(73+81*i)+i*42) % 107 + 1


def union_size(info):
    return sum(map(Counter.total, info[1:4]))


def score(g, edge, i, info, cutoff):
    return (weight(g, edge, i)*info[0]*int(info[-1] >= cutoff)
            + 12*union_size(info))


def reference(g, main):
    m, D, d, r = g.b*g.j, g.D(), g.d, g.r
    common = Counter({g.s-1+g.A: g.s, g.s+116*d: 64*d, g.s+D+17: 30*m,
                      g.s+D: g.c()-64*d-30*m})
    single = Counter({g.s+D+17: 21*m, g.s+D: 12*d-3-int(main)+r-21*m})
    return (int(main), common, single, single,
            comb(g.s, 2) + g.s*g.c() + g.E()+24*m)


def run(d, odd, b, T, seed, skip):
    g = Graph(2048*d+odd, b, T, seed)
    stats = Counter()
    first, last = g.weight(), 0
    realized = False
    while g.r <= g.r1:
        for j in range(g.T):
            assert g.j == j
            left, right, slots = [g.central(i) for i in range(3)]
            m = b*j
            assert all(len(p) == g.r-m for p in [left, right, slots])
            main = {(p, q): (g.main[0][p], g.main[1][q]) for p in left for q in right}
            matching = {t: g.pair(t) for t in slots}
            U, V = reference(g, True), reference(g, False)
            assert U[-1] == V[-1]
            # Touch every fresh central slot on each side and every
            # remaining matching edge. The full crossing is checked
            # by the label selection and a separately chosen deletion.
            for a, c in zip(left, reversed(right)):
                assert profile(g, g.rows, *main[a, c]) == U
                stats["main profiles"] += 1
            for pair in matching.values():
                assert profile(g, g.rows, *pair) == V
                stats["matching profiles"] += 1
            assert g.weight() > last
            last = g.weight()+2999*b-1
            step = (g.r-g.r0)*T+j
            if skip and step % 5 in (1, 3):
                g.step([left[-b:], right[:b], slots[-b:]])
                stats["omissions" if step % 5 == 1 else "overshoots"] += 1
                continue
            # Choose a raw guard and one or two induced count tests.
            # Direct differences depend only on the precomputed profiles.
            ids = range(1 if b == 1 else b-1)
            guard = max(main, key=lambda k: sum(g.labels[x] for x in main[k])) if b > 1 else None
            def diff(edge, i):
                gap = score(g, edge, i, U, U[-1])-score(g, edge, i, V, U[-1])
                assert gap == weight(g, edge, i)-24
                return gap
            taken = []
            for i in ids:
                t = max((t for t in slots if t not in taken), key=lambda t: diff(matching[t], i))
                taken.append(t)
            def slack(k):
                return min(max(0, diff(matching[t], i))-max(0, diff(main[k], i))
                           for i, t in enumerate(taken))
            candidates = [k for k in main if k != guard and slack(k) >= 0]
            assert candidates
            # Include both strict and nonpositive old differences.
            candidates.sort(key=lambda k: sum(diff(main[k], i) for i in ids))
            p, q = candidates[(len(candidates)//2) if step % 2 else 0]
            edge = main[p, q]
            assert profile(g, g.rows, *edge) == U
            ts = [g.new(0, p), g.new(1, q)]
            check_observers(g, edge, ts, stats, not realized and (j > 0 or T == 1))
            realized = realized or j > 0 or T == 1
            # Check the small graphs actually used in the direct comparison.
            sub = g.rows.copy()
            remove(sub, *edge)
            for a, nn in zip(edge, ts):
                add(sub, a, nn[8])
            extra = V[2].copy()
            extra[g.s+g.D()] -= 1
            extra[g.s+g.D()+1] += 1
            assert profile(g, sub, *edge) == (0, V[1], extra, extra, V[-1])
            choices = []
            for pop, fixed in zip([left, right, slots], [[p], [q], taken]):
                choices.append((fixed+[u for u in pop if u not in fixed])[:b])
            g.step(choices)
            remove(g.rows, *edge)
            assert g.weight() == last and all(x & ~y == 0 for x, y in zip(sub, g.rows))
            clique = mask(g.C)
            assert induced(g.rows, clique) == comb(g.H, 2)-1
            if guard is not None:
                a, c = main[guard]
                assert g.rows[a] >> c & 1
                stats["raw guards"] += 1
            new = profile(g, g.rows, *edge)
            for i, t in enumerate(taken):
                outside = matching[t]
                after = profile(g, g.rows, *outside)
                delta = diff(edge, i)
                loss = score(g, edge, i, U, U[-1])-score(g, edge, i, new, U[-1])
                gain = score(g, outside, i, after, U[-1])-score(g, outside, i, V, U[-1])
                assert loss <= delta and gain >= max(0, diff(outside, i)) >= max(0, delta)
                stats["positive" if delta > 0 else "other gaps"] += 1
            stats["responses"] += 1
            add(g.rows, *edge)
        g.complete()
    assert g.weight() > last
    assert stats["sees opposite"] + stats["misses opposite"] == 2*(g.v-2)*stats["responses"]
    print(f"v={g.v} b={b} T={T} first={first} end={g.weight()} responses={stats['responses']}",
          flush=True)
    return stats


if __name__ == "__main__":
    totals = Counter()
    for params in [(24, 0, 1, 1, 7, False), (48, 1, 1, 3, 19, True),
                   (48, 0, 3, 1, 31, False)]:
        totals.update(run(*params))
    print(dict(sorted(totals.items())))
