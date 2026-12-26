"""Check histories with fixed labelled test families and adaptive choices."""
from collections import Counter
from math import comb

from fixture import Fixture, mask
from observations import data, fixed, minimum, compare_rows, View, rounds


def config(g, pair, i):
    # The labelled map is fixed at this position. Two cutoff options,
    # each with a further bit choosing the strict or weak first filter.
    x, y = sorted(g.labels[u] for u in pair)
    code = x*(147+38*i)+y*(79+62*i)+41*i
    threshold = g.M if code % 2 else g.D()+1
    shift = code//2 % 3 == 1
    return threshold, shift, (code//6 % 97)+1


def score(g, pair, i, profile, ref):
    # Used on identity branches. Ordered branches need no gain bound.
    t, _, w = config(g, pair, i)

    def tail(p):
        return sum(z for k, z in p[-1].items() if k >= g.s+t)

    return (w*profile[0]*int(tail(profile) >= tail(ref))
            +12*sum(map(Counter.total, profile[1:4])))


def run(d, odd, b, T, seed, totals):
    g = Fixture(d, b, T, odd, seed)
    first = g.start
    previous = 0
    local = Counter()
    while g.r <= g.r1:
        for j in range(T):
            step = (g.r-g.r0)*T+j
            m = b*j
            old = View(g)
            assert g.j == j and old.weight > previous
            previous = old.weight+3423*b-1
            minimum(g, old.deg, local)
            U, V = fixed(g, True), fixed(g, False)
            left, right, slots = [g.central(i) for i in range(3)]
            assert all(len(seq) == d//24-m for seq in (left, right, slots))
            main = {(p, q): (g.main[0][p], g.main[1][q]) for p in left for q in right}
            pay = {t: g.pair(t) for t in slots}
            for pair in main.values():
                assert data(g, old.rows, old.deg, pair) == U
                local["main profiles"] += 1
            for pair in pay.values():
                assert data(g, old.rows, old.deg, pair) == V
                local["matching profiles"] += 1

            if T > 1 and step in [2, 5]:
                g.step([left[-b:], right[:b], slots[:b]])
                local["omitted" if step == 2 else "overshoot"] += 1
                continue

            def delta(pair, i):
                _, shift, w = config(g, pair, i)
                gap = score(g, pair, i, U, U)-score(g, pair, i, V, U)
                assert gap == w-24
                return 0 if shift else max(0, gap)

            tests = range(max(1, b-1))
            guard = max(main, key=lambda a: sum(g.labels[x] for x in main[a])) if b > 1 else None
            taken = []
            for i in tests:
                taken.append(max((t for t in slots if t not in taken),
                                 key=lambda t: delta(pay[t], i)))

            def slack(a):
                return min(delta(pay[t], i)-delta(main[a], i) for i, t in enumerate(taken))

            choices = [a for a in main if a != guard and slack(a) >= 0]
            assert choices
            choices.sort(key=lambda a: sum(delta(main[a], i) for i in tests))
            p, q = choices[0 if step % 2 == 0 else -1]
            edge = main[p, q]
            ts = [g.new(0, p), g.new(1, q)]
            compare_rows(g, old.rows, old.deg, edge, ts, local)

            # Check the two small direct profiles prior to the whole step.
            g.remove(*edge)
            for x, candidates in zip(edge, ts):
                g.add(x, candidates[8])
            extra = V[2].copy()
            extra[g.s+g.D()] -= 1
            extra[g.s+g.D()+1] += 1
            deg = old.deg.copy()
            for candidates in ts:
                deg[candidates[8]] += 1
            assert data(g, g.rows, deg, edge) == (0, V[1], extra, extra, V[4])
            for x, candidates in zip(edge, ts):
                g.remove(x, candidates[8])
            g.add(*edge)
            for t in taken:
                g.add(*pay[t])
                inserted = (1, *V[1:])
                changed = old.deg.copy()
                for x in pay[t]:
                    changed[x] += 1
                assert data(g, g.rows, changed, pay[t]) == inserted
                g.remove(*edge)
                for x in edge:
                    changed[x] -= 1
                assert data(g, g.rows, changed, pay[t]) == inserted
                local["unaffected insertions"] += 1
                g.add(*edge)
                g.remove(*pay[t])
            assert old.rows == g.rows

            selected = []
            for pop, start in zip((left, right, slots), ([p], [q], taken)):
                selected.append((start+[u for u in pop if u not in start])[:b])
            g.step(selected)
            g.remove(*edge)
            now = View(g)
            assert now.weight == previous
            assert all(now.retained(pay[t], now.all) for t in taken)
            clique = mask(g.C)
            assert sum((g.rows[u] & clique).bit_count() for u in g.C) == 2*(comb(g.H, 2)-1)
            rounds(g, old, now, edge, ts, m, local)
            if guard is not None:
                assert now.retained(main[guard], now.all)
                local["raw guards"] += 1
            for i, t in enumerate(taken):
                assigned = pay[t]
                assert delta(assigned, i) >= delta(edge, i)
                for pair, initial in [(edge, U), (assigned, V)]:
                    if config(g, pair, i)[1]:
                        local["ordered terms"] += 1
                        assert delta(pair, i) == 0
                    else:
                        actual = data(g, now.rows, now.deg, pair)
                        inc = score(g, pair, i, actual, U)-score(g, pair, i, initial, U)
                        assert inc >= (-1 if pair == edge else 1)*delta(pair, i)
                        local["identity terms"] += 1
                local["positive" if delta(edge, i) else "zero"] += 1
            local["responses"] += 1
            g.add(*edge)
            del old, now
        g.complete()
    assert g.start > previous
    print(g.v, b, T, first, g.start, local["responses"], flush=True)
    totals.update(local)


if __name__ == "__main__":
    counts = Counter()
    for params in [(48, 0, 1, 1, 13), (96, 1, 1, 2, 41), (144, 0, 3, 1, 79)]:
        run(*params, counts)
    print(dict(sorted(counts.items())))
