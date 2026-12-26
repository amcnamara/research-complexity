"""Check the directed assignments, gate selectors and parameter identities."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product

R = frozenset(range(4))
EDGES = tuple(map(frozenset, combinations(R, 2)))
REQUESTS = [(e, x) for e in EDGES for x in
            [*(frozenset({k}) for k in R - e), R - e]]
ROWS = ("tournament", "both", "positive", "negative")


def rules(order):
    rim = {(order[i], order[(i + 1) % 4]) for i in range(4)}
    tournament = rim | {(order[i], order[i + 2]) for i in (0, 1)}
    expanded = tournament | {(order[i + 2], order[i]) for i in (0, 1)}
    full = {}
    restricted = {}
    for e, x in REQUESTS:
        if len(x) == 1:
            k, = x
            i, = [i for i, j in permutations(e) if
                  {(k, i), (i, j), (j, k)} <= expanded]
            keep = (k, i) in tournament
        else:
            i, j = next((i, j) for i, j in tournament if {i, j} == e)
            keep = (i, j) in rim
        full[e, x] = i
        if keep:
            restricted[e, x] = i

    def partial(single, double):
        return {(e, x): i for (e, x), i in full.items()
                if (single if len(x) == 1 else double) or (e, x) in restricted}

    first = partial(False, True)
    second = partial(True, False)
    return {"tournament": (first, first), "both": (second, second),
            "positive": (full, restricted), "negative": (restricted, full)}


def assignments():
    missed = Counter()
    for order in permutations(R):
        rows = rules(order)
        assert rows["negative"][0].items() <= rows["positive"][0].items()
        for name, (pos, neg) in rows.items():
            for s, r in enumerate((pos, neg)):
                for e, x in REQUESTS:
                    if (e, x) not in r:
                        missed[name, s, e, x] += 1
                    else:
                        assert r[e, x] in e
            for ((e, x), i), ((d, c), j) in product(pos.items(), neg.items()):
                if i == j and e != d:
                    assert not (x & d and c & e and not (x & c))
    assert len(REQUESTS) == 18
    for s, (favor, oppose) in enumerate([("positive", "negative"), ("negative", "positive")]):
        for e, x in REQUESTS:
            counts = tuple(missed[name, s, e, x] for name in ("tournament", "both", favor, oppose))
            assert counts == ((4, 0, 0, 4) if len(x) == 1 else (0, 8, 0, 8))
            assert 2 * counts[0] + counts[1] == 8
    print("96 signed plans, all 36 requests missed 8 times in the 72-draw law")


def parameters():
    for k in range(1001):
        eps = F(k, 9000)
        q = (1 - 6 * eps) / (1 - 3 * eps)
        alpha = 1 / (2 - q)
        assert (1 - alpha * q) / 6 == alpha * (1 - q) / 3 == eps
        t = (1 - 3 * eps) / (1 + 3 * eps)
        assert (3 * t - 1) / (2 * t) == q
        maj = sum(t**i * (1 - t)**(7 - i) * c for i, c in enumerate((35, 21, 7, 1), 4))
        assert maj >= q
    for m in range(1, 1001):
        q = F(m, 2*m - 1)
        assert 1 - (1 - q) / (3 * (2 - q)) == F(8, 9) + F(1, 9 * (3*m - 2))
    print("1001 exact rational error checks and 1000 minterm counts")


if __name__ == "__main__":
    assignments()
    parameters()
