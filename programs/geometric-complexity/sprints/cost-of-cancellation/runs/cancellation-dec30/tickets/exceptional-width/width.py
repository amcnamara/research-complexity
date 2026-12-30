"""Exact finite checks of the four-row identities and the prefix readings."""
from itertools import combinations, permutations, product
from math import factorial
from cones import rank


def rho(i, j, m):
    return min((i-j) % m, (j-i) % m)


def twins(m):
    s = 2*m
    count = 0
    for i, j in combinations(range(m), 2):
        a, b = 2*i, 2*i+1
        c, d = 2*j, 2*j+1
        dist = rho(i, j, m)
        assert dist
        pattern = {tuple(sorted(e)): h for e, h in [
            ((a, c), 1), ((b, d), 1), ((a, d), -1), ((b, c), -1)]}
        for u, v in permutations(range(s), 2):
            vals = [0]*(m//2+1)
            for left, right in product(range(2), repeat=2):
                p = {}
                if left:
                    p.update({a: b, b: a})
                if right:
                    p.update({c: d, d: c})
                initial = {b: c, c: b}
                def group(x):
                    y = p.get(x, x)
                    return initial.get(y, y)//2
                vals[rho(group(u), group(v), m)] += (-1)**(left+right)
            expected = [0]*len(vals)
            value = 2*pattern.get(tuple(sorted((u, v))), 0)
            expected[0], expected[dist] = value, -value
            assert vals == expected
            count += 1
    print("groups", m, "ordered support checks", count)


def sparse_markers():
    # Cycle distances 1 and 2 deleted, then restrict to neighbors of vertex 0.
    n = 61
    edge = lambda i, j: rho(i, j, n) > 2
    V = [i for i in range(n) if edge(i, 0)]
    sets = [(i, i+10) for i in range(4, 12)]
    used = {x for C in sets for x in C}
    assert len(used) == 2*len(sets) and used <= set(V)
    assert all(edge(*C) and all(any(edge(x, y) for y in C) for x in V) for C in sets)
    rest = [v for v in V if v not in used]
    selectors, payload = rest[::2], rest[1::2]
    assert min(sum(edge(i, j) for j in payload) for i in selectors) >= 15
    # Only 15 selectors are needed. Four address bits and four threshold bits.
    print("reference neighbors", len(V), "connected dominating pairs", len(sets))


def profiles():
    # Two selectors with different missing edges. All ranks vary independently.
    neighbors = [(0, 1, 2), (1, 2, 3)]
    m = 3
    hmax = 3
    penalty = 2*hmax+1
    all_orders = list(product(*(permutations(v) for v in neighbors)))
    assert len(all_orders) == factorial(m)**len(neighbors)
    tests = readings = 0
    for address in range(2):
        for y in product([0, 1], repeat=2):
            score = sum(b*(1-2*(i ^ address).bit_count()) for i, b in enumerate(y))
            assert score <= 1 and (score == 1) == (sum(y) == y[address] == 1)
    def slack(order, h, chosen):
        # Price restricted by the equalities of marker copies and selector choice.
        return h*h - (2*h-penalty)*len(chosen) - sum(
            penalty-(2*r-1) for r, j in enumerate(order, 1) if j in chosen)
    responses = []
    for orders in all_orders:
        for order in orders:
            for h, bits in product(range(hmax+1), product(range(2), repeat=4)):
                chosen = {j for j, x in enumerate(bits) if x}
                value = slack(order, h, chosen)
                assert value >= 0 and (value == 0) == (chosen == set(order[:h]))
                tests += 1
        for ref in all_orders:
            response = []
            for order, reference in zip(orders, ref):
                old = 0
                for a, j in enumerate(reference, 1):
                    now = slack(order, a, reference[:a])
                    assert now-old == 2*(order.index(j)+1-a)
                    response.append(now-old)
                    old = now
                    readings += 1
            if ref == all_orders[0]:
                responses.append(response)
    assert len(set(map(tuple, responses))) == len(all_orders)
    # Fixing one selector leaves the other selector's rank responses two-dimensional.
    k = rank(responses)
    assert k == 4 and len(responses) <= m**k
    print("profiles", len(all_orders), "scores", tests, "readings", readings, "rank", k)


if __name__ == "__main__":
    for groups in (4, 5, 8, 11):
        twins(groups)
    sparse_markers()
    profiles()
