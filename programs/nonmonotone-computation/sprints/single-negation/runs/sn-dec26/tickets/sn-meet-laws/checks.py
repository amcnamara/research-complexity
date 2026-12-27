"""Finite controls for prefix.md, coupling.md and packing.md. Standard library only."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, prod


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def antichains(n):
    # n <= 4. Every monotone truth table occurs once via its minimal words.
    for subset in range(1 << (1 << n)):
        xs = [bit.bit_length() - 1 for bit in bits(subset)]
        if all(x & y != x for x, y in combinations(xs, 2)):
            yield xs


def truth_tests():
    tables = intervals = sources = projections = 0
    for n in range(1, 5):
        full = (1 << n) - 1
        cube = range(1 << n)
        for yes in antichains(n):
            tables += 1
            g = [any(x & y == y for y in yes) for x in cube]
            for j in range(n):
                clipped = [x & ~(1 << j) for x in yes]
                assert len(set(clipped)) == len(yes)
                prices = [(i + 1, n + 2 - i) for i in range(n)]
                masses = [
                    prod(prices[i][(x >> i) & 1] for i in range(n) if i != j)
                    for x in yes
                ]
                assert sum(masses) <= (n + 3) ** (n - 1)
                projections += 1

            for b in range(n + 1):
                for p in range(b + 1):
                    # States are the subsets fixed to zero. Check both stopping rules.
                    @cache
                    def rows(mask, use_prefix):
                        live = full ^ mask
                        j = b - mask.bit_count()
                        if use_prefix and j == p - 1:
                            return [g[x & live] or (x & live).bit_count() > j for x in cube]
                        children = []
                        if use_prefix or j != p:
                            children = [rows(mask | i, use_prefix) for i in bits(live)]
                        ans = []
                        for x in cube:
                            v = x & live
                            t = v.bit_count()
                            single = t > j or (t == j and g[v])
                            pass_count = sum(child[x] for child in children)
                            ans.append(single or pass_count >= live.bit_count() - j + 1)
                        return ans

                    upper = rows(0, False)
                    intervals += 1
                    assert rows.cache_info().currsize == sum(
                        comb(n, k) for k in range(b - p + 1)
                    )
                    for x in cube:
                        t = x.bit_count()
                        assert upper[x] == (t > b or (t >= p and g[x]))
                    if not p:
                        continue
                    parent = rows(0, True)
                    sources += 1
                    for x in cube:
                        t = x.bit_count()
                        lower = g[x] or t >= p
                        assert (upper[x] or (lower and t < p)) == parent[x] == (t > b or g[x])
                    rows.cache_clear()
    print("monotone tables, intervals, source splits, projections", tables, intervals, sources, projections)


def ball_tests():
    trials = draws = removals = remaining = 0
    for n in range(1, 4):
        cube = range(1 << n)
        for yes in antichains(n):
            g = [any(x & y == y for y in yes) for x in cube]
            if g[0] or not g[-1]:
                continue
            for b in range(1, n + 1):
                rejects = [x for x in cube if x.bit_count() <= b and not g[x]]
                for p in range(1, b + 1):
                    radius = 4 * (b - p)
                    for indices in range(1, 1 << len(rejects)):
                        law = {
                            x: 1 + x % 3
                            for j, x in enumerate(rejects) if indices >> j & 1
                        }
                        mass = sum(law.values())
                        trials += 1
                        # delta = 1/3. Materialize the AND of actual rejection clauses.
                        tests = [g[x] or x.bit_count() >= p for x in cube]
                        count = 0
                        for z in cube:
                            group = [x for x in rejects if (x ^ z).bit_count() <= radius]
                            if 3 * sum(law.get(x, 0) for x in group if tests[x]) <= mass:
                                continue
                            tests = [tests[v] and all(v & ~x for x in group) for v in cube]
                            removals += 1
                            count += 1
                        assert count < 3 and all(tests[x] for x in cube if x not in rejects)
                        for z in cube:
                            assert 3 * sum(c for x, c in law.items() if tests[x]
                                           and (x ^ z).bit_count() <= radius) <= mass
                        hits = sum(cx * cy for x, cx in law.items() for y, cy in law.items()
                                   if tests[x & y])
                        assert 3 * hits <= mass * mass
                        remaining += int(hits > 0)
                        draws += len(law) ** 2
    assert remaining > 0
    print("laws, ordered pairs, ball removals, positive residuals", trials, draws, removals, remaining)


def graph_tests():
    graphs = inclusions = clusters = 0
    n = 5
    pairs = list(combinations(range(n), 2))
    sets = range(1 << n)
    # Shearer inclusion law with x = 1/5 for D = 4. Use denominator den**n.
    num, den = 4**4, 5**5
    for mask in range(1 << len(pairs)):
        graphs += 1
        edges = [pair for j, pair in enumerate(pairs) if mask >> j & 1]
        nbr = [set() for _ in range(n)]
        for i, j in edges:
            nbr[i].add(j)
            nbr[j].add(i)
        nodes = [{i for i in range(n) if a >> i & 1} for a in sets]
        indep = [all(not (nbr[i] & group) for i in group) for group in nodes]
        target = [num ** len(nodes[a]) * den ** (n - len(nodes[a])) if indep[a] else 0
                  for a in sets]
        probs = target.copy()
        for i in range(n):
            for a in sets:
                if not a >> i & 1:
                    probs[a] -= probs[a | (1 << i)]
        assert min(probs) >= 0 and sum(probs) == den**n
        for a in sets:
            assert sum(probs[b] for b in sets if a & b == a) == target[a]
            inclusions += 1
            group = nodes[a]
            induced_path = any(k not in nbr[i] for j in group
                               for i, k in combinations(nbr[j] & group, 2))
            clique_union = all(nbr[i] & group - {k} == nbr[k] & group - {i}
                               for i, k in edges if i in group and k in group)
            assert clique_union == (not induced_path)
            if not clique_union:
                continue
            clusters += 1
            for b in sets:
                if indep[b]:
                    # Closed neighborhoods label distinct cliques on any packing.
                    active = group & nodes[b]
                    labels = {frozenset({i} | (nbr[i] & group)) for i in active}
                    assert len(labels) == len(active)
    print("graphs, inclusion probabilities, induced clique unions", graphs, inclusions, clusters)


def biclique_tests():
    d = 32
    for u, feasible in [(Fraction(3547, 100000), True), (Fraction(3548, 100000), False)]:
        side = [comb(d, k) * u**k * (1-u)**(d-k) for k in range(d + 1)]
        assert sum(side) == 1
        joint = {(k, 0): side[k] for k in range(2, d + 1)}
        joint.update({(0, k): side[k] for k in range(2, d + 1)})
        joint[1, 1] = side[1]
        joint[0, 0] = side[0] - sum(side[2:])
        assert (min(joint.values()) >= 0) == feasible
        if feasible:
            for i, k in product(range(2), range(d + 1)):
                assert sum(v for pair, v in joint.items() if pair[i] == k) == side[k]
            assert all(a * b == 0 or a == b == 1 for a, b in joint)
    print("32 by 32 boundary bracketed in (0.03547, 0.03548)")


if __name__ == "__main__":
    truth_tests()
    ball_tests()
    graph_tests()
    biclique_tests()
