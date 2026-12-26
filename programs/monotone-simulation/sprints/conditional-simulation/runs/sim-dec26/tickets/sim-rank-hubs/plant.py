"""Finite checks of the pivot proof. No search over ranks or circuits."""

from itertools import combinations
from random import Random


def tables(d):
    # All increasing truth tables on d bits, split at the last input.
    t = [0, 1]
    for i in range(d):
        t = [a | b << (1 << i) for a in t for b in t if a & ~b == 0]
    return t


def pivots():
    d = 4
    count = gains = losses = changed = 0
    for t in tables(d):
        g = [(t >> x) & 1 for x in range(1 << d)]
        for bit in range(d):
            p = 1 << bit
            for x in range(1 << d):
                if x & p or g[x] or not g[x | p]:
                    continue
                for internal in range(1 << d):
                    if p & internal:
                        continue
                    # Check each residual witness and all further additions.
                    count += 1
                    for extra in range(1 << d):
                        y = x | p | extra
                        assert g[y] and not g[x]
                        gains += 1
                        changed += bool(extra & internal & ~x)
                        if not g[y & ~p]:
                            # A loss implies residual sensitivity at the new
                            # internal setting, independently of the old one.
                            assert g[(y & ~p) | p] and (y & internal) == ((y & ~p) & internal)
                            losses += 1
    return len(tables(d)), count, gains, changed, losses


def star_scores(v=180):
    # Linear-size, different hub sets. Every edge is a hub somewhere.
    # Tests use triangles and their duals, with nonnegative tied weights.
    rng = Random(204184)
    h = (v + 1) // 2
    def edge(a, b): return (a, b) if a < b else (b, a)
    edges = list(combinations(range(v), 2))
    core = set(combinations(range(h), 2))
    outside = sorted(set(edges) - core)
    rng.shuffle(outside)
    cut = len(outside) // 3
    base = core | set(outside[:cut])
    opt = set(outside[cut:2*cut])
    # A direct sufficient condition for uniqueness on these samples.
    # Outsiders miss core vertices and a clique can use only a limited number
    # of outsiders in the final graph.
    final = base | opt
    # A proper coloring of the outside graph improves the cardinality bound.
    classes = []
    for i in range(h, v):
        for group in classes:
            if all(edge(i, a) not in final for a in group):
                group.append(i)
                break
        else:
            classes.append([i])
    missing = min(sum(edge(i, a) not in final for a in range(h)) for i in range(h, v))
    # It also suffices to have more missing vertices collectively for
    # every possible pair of outsiders than the number of classes.
    pair_missing = min(sum(edge(i, a) not in final or edge(j, a) not in final
                           for a in range(h)) for i, j in combinations(range(h, v), 2))
    assert missing >= 2 and pair_missing > len(classes)

    def make_order(a, disj):
        tail = [(i, j) for i, j in edges if i != a and j != a]
        rng.shuffle(tail)
        rows = []
        for k, f in enumerate(tail):
            link = (edge(a, f[0]), edge(a, f[1]))
            w = (len(tail) - k + 30) // 31
            ok = all(e not in final for e in link) if disj else all(e in base for e in link)
            rows.append((w, f, link, f in opt and ok))
        return rows

    def score(rows, disj, x):
        gate = any if disj else all
        return sum(w for w, f, link, _ in rows if gate(e in x for e in (f, *link)))

    used = set()
    successful = hits = 0
    for _ in range(12):
        selected = rng.sample(range(v), 3)
        orders = [(make_order(a, j == 2), j == 2) for j, a in enumerate(selected)]
        # The finite test directly counts available pivots. The asymptotic
        # constants in the theorem are not used on this small sample.
        eligible = {f for f in core if set(f).isdisjoint(selected)}
        prefix = 1100
        for rows, _ in orders:
            eligible.difference_update(row[1] for row in rows[:prefix])
        e = rng.choice(sorted(eligible))
        y = set()
        for rows, disj in orders:
            good = [f for w, f, link, ok in rows[:prefix] if ok and f not in used]
            assert good
            successful += len(good)
            y.add(good[0])
        y.update(rng.sample(sorted(opt - used - y), 5 - len(y)))
        x = base | used
        after = (x - {e}) | y
        for rows, disj in orders:
            before = score(rows, disj, x)
            hits += score(rows, disj, x - {e}) < before
            assert score(rows, disj, after) >= before
        assert len(after) == len(x) + 4
        used.update(y)
    return len(classes), missing, pair_missing, successful, hits, len(used)


if __name__ == "__main__":
    print("tables, witnesses, gains, changed contexts, losses", pivots())
    print("classes, minimum missing, pair minimum, pivots, losses, additions", star_scores())
