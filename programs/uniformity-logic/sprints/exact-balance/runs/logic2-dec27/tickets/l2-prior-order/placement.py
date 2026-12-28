"""Exact finite checks for placement.md. The graph fixtures use separate voting rules."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, perm


def add(table, key, p):
    table[key] = table.get(key, 0) + p


def placements():
    # Uniformly label an oriented P5. Centre order is orientation order.
    # Only queried degrees are votes. Keep every visible neighbour name.
    names = tuple(range(1, 7))
    pool = names[1:]
    winners = {2, 3}
    paths = list(permutations(pool))
    checks = Counter()
    direct, recovered, uncoloured = {}, {}, {}
    for size in range(4):
        for a in combinations(names, size):
            votes = Counter()
            truth = Counter()
            marg = Counter()
            for path in paths:
                ballot = {path[0], path[-1]}
                balls = tuple((x, tuple(sorted(y for i, y in enumerate(path)
                                               if abs(i - path.index(x)) == 1))
                               if x != 1 else ()) for x in a)
                order = tuple(x for x in path if x in a)
                obs = balls, order
                visible = (set(a) | {y for _, ns in balls for y in ns}) - {1}
                votes[obs, frozenset(visible), frozenset(visible & ballot)] += 1
                marg[obs] += 1
                if ballot == winners:
                    truth[obs] += 1
            q, back = {}, {}
            for (obs, visible, ones), freq in votes.items():
                v, u = len(visible), len(ones)
                weight = Fraction(perm(2, u) * perm(3, v - u), perm(5, v))
                p = Fraction(freq, len(paths))
                assert weight > 0
                if ones == visible & winners:
                    add(q, obs, p / weight)
                add(back, obs, (p / weight) * weight)
            direct[a] = {obs: Fraction(freq, 12) for obs, freq in truth.items()}
            uncoloured[a] = {obs: Fraction(freq, 120) for obs, freq in marg.items()}
            assert direct[a] == q and sum(q.values()) == 1
            assert back == uncoloured[a]
            recovered[a] = q
    # Undo the group average independently by actual renamings.
    average = {a: {} for a in recovered}
    for a, table in recovered.items():
        for obs, mass in table.items():
            balls, order = obs
            for image in paths:
                ren = dict(zip(names, (1,) + image))
                new_a = tuple(sorted(ren[x] for x in a))
                new_obs = (tuple(sorted((ren[x], tuple(sorted(ren[y] for y in ns)))
                                        for x, ns in balls)), tuple(ren[x] for x in order))
                add(average[new_a], new_obs, mass / len(paths))
        if len(a) == 3:
            continue
        for x in set(names) - set(a):
            projected = {}
            for (balls, order), mass in recovered[tuple(sorted(a + (x,)))].items():
                event = (tuple(b for b in balls if b[0] != x), tuple(y for y in order if y != x))
                add(projected, event, mass)
            assert table == projected
            for balls, _ in table:
                checks["isolate" if x == 1 else "visible" if any(x in ns for _, ns in balls)
                       else "fresh winner" if x in winners else "fresh loser"] += 1
    assert average == uncoloured
    return dict(checks)


def block_fixture(m, k):
    # 2m blocks, m of each kind. Positions represent distinct queried blocks.
    ballot_law = {}
    ordered = {}
    for ones in combinations(range(2 * m), m):
        a = tuple(int(i in ones) for i in range(k))
        add(ballot_law, a, Fraction(1, comb(2 * m, m)))
    for a in product((0, 1), repeat=k):
        j = sum(a)
        p = Fraction(perm(m, j) * perm(m, k - j), perm(2 * m, k))
        assert ballot_law[a] == p
        classes = (1, 0) if j == 1 else (0, 1)
        for order in permutations(range(k)):
            if tuple(a[i] for i in order) == (classes[0],) * a.count(classes[0]) + (
                    classes[1],) * a.count(classes[1]):
                add(ordered, (a, order), p / (perm(j, j) * perm(k - j, k - j)))
    assert sum(ordered.values()) == 1
    mixed = 0
    extra = 0
    for (a, order), mass in ordered.items():
        if a[0] and not a[1] and order.index(0) < order.index(1):
            mixed += mass
            extra += mass * a[2]
        for i in range(k - 1):
            ren = list(range(k))
            ren[i], ren[i + 1] = ren[i + 1], ren[i]
            assert ordered[tuple(a[r] for r in ren), tuple(ren[r] for r in order)] == mass
    assert mixed > 0 and extra == 0
    return mixed


def collapsed():
    # i=0, j=1, r=2. Select the global first item as predecessor of every other.
    for n in range(4, 9):
        count = Counter()
        for order in permutations(range(n)):
            v = int(order.index(0) < order.index(1))
            w = [int(order[0] == t and order[0] != 1) for t in range(n)]
            assert sum(w) * v == v
            count["base"] += (w[0] + (n - 2) * w[2] - 1) * v
            count["lifted"] += (w[0] + (n - 2) * w[2] - 1) * w[2] * v
        assert count["base"] == 0 and count["lifted"] > 0
        assert Fraction(count["lifted"], perm(n, n)) == Fraction(n - 3, 2 * n)


if __name__ == "__main__":
    print(placements())
    print([block_fixture(m, k) for m, k in ((3, 3), (4, 3), (4, 4), (5, 5))])
    collapsed()
    print("all identities and adverse tests passed")
