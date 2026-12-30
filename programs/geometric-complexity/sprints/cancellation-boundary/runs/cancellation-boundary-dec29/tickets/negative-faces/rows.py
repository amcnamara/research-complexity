"""Free sums and projection counts on a three-edge bipartite matching control."""

from itertools import product


def valid(x):
    # A three-edge path in edge order, with two pairs of adjacent edges.
    return (x & 3) != 3 and (x & 6) != 6


def conflict(x):
    return int((x & 3) == 3) + int((x & 6) == 6)


def check():
    options = [x for x in range(8) if valid(x)]
    labels = list(range(1, 8))
    bound = {w: max((s & w).bit_count() for s in options) for w in labels}
    states = list(product(range(8), range(8), range(2), range(2)))
    exposed, violations = {}, {}
    for z in states:
        a, b, i, j = z
        violations[z] = (
            conflict(a) + conflict(b) + a.bit_count() * b.bit_count() + i * j
        )
        if not violations[z]:
            exposed[z] = (a * i, a * j, b * i, b * j)
    expected = {
        tuple(s if i == slot else 0 for i in range(4))
        for s in options
        for slot in range(4)
    }
    assert set(exposed.values()) == expected
    menus = ties = loose = boxes = 0
    for menu in product(labels, repeat=4):
        opt = max(bound[w] for w in menu)
        truth = set()
        actual = set()
        for z, out in exposed.items():
            if sum((w & x).bit_count() for w, x in zip(menu, out, strict=True)) == opt:
                truth.add(z)
        for z in states:
            a, b, i, j = z
            rewards = i * ((a & menu[0]).bit_count() + (b & menu[2]).bit_count())
            rewards += j * ((a & menu[1]).bit_count() + (b & menu[3]).bit_count())
            value = rewards - 65 * violations[z]
            assert value <= opt
            if value == opt:
                actual.add(z)
        assert actual and actual == truth
        for w in menu:
            for s in options:
                payoff = (w & s).bit_count()
                # Inject a different scalar error for different menus.
                defect = menu[0].bit_count() - 1
                slack = opt + defect - payoff
                padding = 2 + 2 - (opt + defect)
                assert min(slack, padding) >= 0
                assert slack + padding == 4 - payoff
                boxes += 1
        loose += opt < 2
        ties += len(truth)
        menus += 1
    return len(exposed), len(expected), menus, ties, loose, boxes


def subsets(a):
    s = a
    while True:
        yield s
        if s == 0:
            return
        s = (s - 1) & a


def rank_selection():
    # Toy row costs are cardinalities of unions. Only monotonicity
    # and subadditivity of the cost enter the selection argument.
    tests = shortages = 0
    for costs in product(range(1, 8), repeat=4):

        def rank(mask):
            names = 0
            for j, c in enumerate(costs):
                if (mask >> j) & 1:
                    names |= c
            return names.bit_count()

        # At most 2^2 rows. Compare the merit by cross multiplication.
        h = 15
        for s in subsets(15):
            if s and rank(s) ** 2 * h.bit_count() > rank(h) ** 2 * s.bit_count():
                h = s
        shortages += h != 15
        assert 2 * rank(h) >= rank(15)
        for z in subsets(h):
            assert z.bit_count() * rank(h) <= h.bit_count() * 2 * rank(z)
            tests += 1
    return tests, shortages


if __name__ == "__main__":
    print("face words, images, menus, ties, loose, slacks", check())
    print("subset checks, proper selections", rank_selection())
