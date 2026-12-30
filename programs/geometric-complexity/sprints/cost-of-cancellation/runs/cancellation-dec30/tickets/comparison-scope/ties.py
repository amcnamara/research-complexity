"""Exact finite comparisons. No external packages or optimization primitives."""
from itertools import combinations, product


def subsets(vertices):
    return [frozenset(s) for i in range(len(vertices) + 1) for s in combinations(vertices, i)]


def separates(arcs, a, b, deleted):
    reached = a - deleted
    while reached.isdisjoint(b):
        step = reached | {v for u, v in arcs if u in reached and v not in deleted}
        if step == reached:
            return True
        reached = step
    return False


def best(cost, cuts):
    entries = [(cost(x), x) for x in cuts]
    value = min(v for v, _ in entries)
    return value, {x for v, x in entries if v == value}


def compare(k, original, torso):
    y = frozenset(range(k))
    requests = list(product(subsets(y), repeat=2))
    cuts = []
    for arcs in (original, torso):
        deletions = subsets(sorted(y.union(*arcs)))
        cuts.append({(a, b): [x for x in deletions if separates(arcs, a, b, x)]
                     for a, b in requests})
    unit = {pair: min(map(len, winners)) for pair, winners in cuts[0].items()}
    assert all(unit[pair] == min(map(len, cuts[1][pair])) for pair in requests)
    # Scale by four. The discounted set varies with the price.
    count = 0
    for discount in product((0, 1, 4), repeat=k):
        marked = {v for v in y if discount[v]}
        traces = subsets(sorted(marked))

        def reward(x):
            return sum(discount[v] for v in x & marked)

        def actual(x):
            return 4 * len(x) - reward(x)

        for a, b in requests:
            target = best(lambda f: 4 * unit[a | f, b | f] - reward(f), traces)
            for graph in cuts:
                value, winners = best(actual, graph[a, b])
                assert (value, {x & marked for x in winners}) == target
            count += 1
    return count, cuts


def paths():
    count, cuts = compare(2, [(0, 2), (2, 1)], [(0, 1)])
    request = frozenset([0]), frozenset([1])
    y = {0, 1}
    full, short = [graph[request] for graph in cuts]
    assert [len(best(len, graph)[1]) for graph in (full, short)] == [3, 2]
    assert [best(lambda x: len(x) + len(x & y), graph)[0] for graph in (full, short)] == [1, 2]
    more, cuts = compare(4, [(0, 4), (1, 4), (4, 5), (5, 2), (5, 3)],
                         [(0, 5), (1, 5), (5, 2), (5, 3)])
    request = frozenset([0, 1]), frozenset([2, 3])
    wins = [best(lambda x: 4 * len(x) - len(x & set(range(4))), g[request]) for g in cuts]
    assert wins == [(4, {frozenset([4]), frozenset([5])}), (4, {frozenset([5])})]
    print(f"{count + more} request-price pairs. Neutral trace, surcharge and interior ties differ.")


def matchings():
    # Match vertex 1 first. The other pair is forced.
    first = (2, 3, 4)
    score = {j: -int(j == 2) * int(j in (2, 3)) for j in first}
    assert [j for j in first if score[j] == max(score.values())] == [3, 4]
    f = {(s, t): max(0, s - t) for s, t in product((0, 1), repeat=2)}
    interaction = f[1, 1] - f[1, 0] - f[0, 1] + f[0, 0]
    assert interaction == -1 and 10 + 10 + f[1, 1] == 20
    print("K4 winners through 13 and 14. Clipping the port interaction adds one.")


def words():
    # The third generator is a common five-cycle, so each action is transitive.
    a, b = (1, 0, 3, 2, 4), (2, 3, 0, 1, 4)
    fixed = lambda p: sum(i == j for i, j in enumerate(p))
    assert fixed(a) == fixed(b) == 1
    assert [fixed(tuple(a[j] for j in p)) for p in (a, b)] == [5, 1]
    print("The two generator readings agree separately. The product has 5 versus 1 fixed points.")


if __name__ == "__main__":
    paths()
    matchings()
    words()
